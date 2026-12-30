Curated by Paata Ivanisvili

# N162, B8: hostile audit of `n162_B8_audit_version/constructor_B8.md` (md5 69ab8959…)

Started Wednesday 30 December 2026, 11:42 PT. STATUS: final version (five cosmetic remarks, no fix needed for the validity).

## 0. Verdicts (final)

| Statement | Verdict |
|---|---|
| Theorem 1 (every infinite compact K, every τ-Leja sequence) | VALID |
| Theorem 2 (uniformly perfect K; both statements, for w_n′(x_k) and for Λ_n) | VALID |
| Lemmas 1–16, Propositions 8 and 9 | VALID (each checked; cosmetic remarks to 4.1, 3.4, 12(c)) |

## 1. Table: step, what I checked, result

First pass, line by line (B7 was audited by me before: `n162_B7_audit_hostile.md`; I use it).

| Step | What I checked | Result |
|---|---|---|
| Section 2 | ε = δ_N/(1000A) is admissible in B7; Lam ≤ CL, kap ≤ CL; (2.1)–(2.3) are (3.6), (3.7), 3.4 and (3.10) of B7 for this ε | ok |
| Lemma 1 | ψ_{k_2} ≤ G^{S*}(x_j,·) by the minimum principle in D_{k_2}; c^{S_t}(x_j) = Σ_{r≤t}p_rc_r; telescoping of (2.5) of B7 gives G^{S*}(x_j,x_t) = λ_tp_t+Σ_{t<s<t_1}p_sG_s(s,t) | ok |
| 3.1 | isolated sets are nested; (3.1), (3.2): Y_i has the largest index in C_i, so R_s ≥ dist(C_i,rest) = Ad_i | ok |
| 3.2 | Poisson kernel between (M−1)/(M+1) and its inverse; acceptance probability exactly kM given w; start on a circle of radius ≤ R_b/100 gives the same hitting law | ok |
| Lemma 2 | (2.1) of B6 = harmonicity of log\|·−x\| minus the Green function at ∞; occupation only inside B(Y_m,Md_m); 1.06, 0.2, 20M recomputed | ok |
| Lemma 3 | uses failures for the mean and the clean chain for the iteration; the non-clean part is ≤ (2/M)(8L+Dmax⁺) | ok |
| 3.4, Lemma 4 | clusters are taken relative to E_b ⊃ S(k); a clean jump that hits S_m lands at Y_m; if Y_m ∉ S(k), C_m contains no node of S(k) | ok; see Section 3 |
| Lemma 5, Exc, (3.3) | log 99 > 4; #Exc by the factor 9; Harnack with ratio 1/10 | ok |
| Lemma 6 | (4.1) by the symmetry of g_k; departure lowers the energy by ≥ 4p_t²; new mass costs ≤ 3c·θ | ok; see Section 3 |
| Lemma 7 | maximal inequality for supermartingales; T_i by Lemma 5 for k(i−1) and Lemma 1 for k(i); telescoping of h_i | ok |
| Prop. 8 | Cauchy–Schwarz over the pairs (k,m) | ok |
| Lemmas 10, 11 | 40A ≤ kapA/2−1; children at distance ≥ t_n/(4kapA); Σ2^{−n−1}(n+1) bounded, so only log A enters | ok |
| Lemma 12 | (a) log(1.561) = 0.445 ≤ 1/2, log 6; (b) iteration; (c) mean values log max(·,d/2) | ok |
| Lemmas 13, 14, 15 | separation of the Y_i by R_s; at most CL dyadic scales; log L ≤ a | ok |
| Lemma 16, Prop. 9 | covered length grows by ≤ K+5 per jump and pays (G_out−K)⁺; telescoping of log R and of Pcov | ok |
| Section 6 | case Gam > L⁶; convex combination with weight 1/Lam; absorption of Gam; closing for all pairs (l,t) | ok |

## 2. Issues (fatal / to be fixed / cosmetic) with fixes

Fatal: none. To be fixed: none. Cosmetic:
1. 4.1, definition of A(k,m): add "and ψ_k(x_s) ≥ N^{−3}". Otherwise A(k,m) can contain rare nodes for one value of m, and then E J is not exactly Σθ(k,m). Lemma 6 holds for every subset of A(k,m) with the same proof.
2. 3.4: "Before this landing W does not leave D_k" → "Before W hits the circle S_m of the jump that lands in S(k), W does not leave D_k; all waiting positions before this landing are in D_k".
3. Lemma 12(c): f(z) ≥ log(3.7s) and f(w) ≤ log(1.3s) use the mean value ∫log|z−y| over |y−Y_m| = d_m/2, which is log max(|z−Y_m|,d_m/2); say so, because for m = i the radius d_i/2 may be as large as s/2.
4. Section 6: C(ℓ) is at most a power of 1+ℓ (Section 3.4 below); worth stating.
5. Section 6, last step: say that for the last node t the definitions of kap, B_k, n_0 and "rare" use t, while L, A, M, ε stay those of N.

## 3. The points that decide the validity, own derivations

### 3.1 Where the logarithm is saved, and where the old bound is used

In B7 a landing costs its self-energy λ_s ~ L, and the number V of landings is ~ kap(Hmax/Lam)^{1/2}; this gives Dmax ~ L·kap². In B8 a landing costs only a³ = (30 log L)³ on average (Prop. 9), and V ≤ C·kap·(a·Hmax)^{1/2}+… (Prop. 8); so Dmax ≤ a³·kap·(a·Dmax)^{1/2} gives Dmax ~ a⁷kap², and the term a⁷·kap·L comes from the absorption of Gam. The gain is real, because the two estimates use different chains: the *cost* is counted along the clean chain (radii d_i ≥ R/L³⁰ relative to the local distance), the *number of landings* is bounded by Green functions of discs of radius 2ε, whose sums Σψ_k are controlled by the exact identity of B7.
The old bound Dmax ≤ CL⁴ ((2.3), from (3.10) of B7) is used in three places, always only as "polynomial in L": (i) Hmax ≤ CL⁴, so that a_1 ≤ Ca and the case Gam > L⁶ is impossible; (ii) (2/M)V·Dmax ≤ C, because M = L²⁰; (iii) the theorem for L ≤ C(ℓ). A factor log n of the old bound never enters the new one. No circularity: (6.2) holds for every pair (l,t) with the same finite number Hmax.

### 3.2 Lemma 6 by two independent copies (own proof)

Fix k, m, A′ = A(k,m), c = 2^{1−m}. Let V_t, V′_t be the waiting positions of two independent copies of the clean chain before the departure number t, and Z_t = g_k(V_t,V′_t), with Z_t = 0 if a copy is dead or has landed in S(k). Start at the first index-time 𝒯 at which both copies have landed at A′ at some time.
(1) If only one copy moves at time t, Z does not grow in the mean (Lemma 4 with z = position of the other one). If both wait at x_t, move them one after the other; the first one travels freely up to the boundary of B = B(x_t,0.9R_t), and there the mean of Z drops by at least ∬g_B over two circles about x_t of radius ≤ R_t/100, i.e. by ≥ log 90 > 4.
(2) E Z_𝒯 ≤ 2cθ: one copy has just landed at A′ for the first time, at a point z; the other one has visited A′ before; given z, the mean of g_k(V′,z) on this event is ≤ c by (4.1); the two roles of the copies give the factor 2, and P(a copy visits A′) = θ.
(3) For t ∈ A′ both copies wait at x_t with probability p_t², and then 𝒯 ≤ t. So 4Σ_{t∈A′}p_t² ≤ E Z_𝒯 ≤ 2cθ.
This is Lemma 6, even with a better constant. (4.1) is E_{x_j}[g_k(W_τ,z)] = E_z[ψ_k(W_{τ′})] ≤ c, the symmetry of g_k−g_{D_k∖F}. What is used about the chain: only that it is a killed Brownian path, that all waiting positions at A′ lie in F = {ψ_k ≤ c}, and that a departure from x_t runs freely through B(x_t,0.9R_t).

### 3.3 Paths and small discs (3.4), covered length (Lemma 16)

*3.4.* From x_b (b not in S(k)) all nodes of S(k) belong to E_b. A disc of radius 2ε about x_i ∈ C_m lies in B(Y_m,d_m), so it can be met only after a hit of S_m. In a clean jump the first circle that is hit decides the landing. If Y_m ∈ S(k), the jump is the landing in S(k), and only waiting positions before it are used. If Y_m ∉ S(k), then C_m ∩ S(k) = ∅ (Y_m has the largest index, S(k) is an upper set), and the excursion stays at distance ≥ (A−M−1)d_m from S(k). For jumps with failures this is false; this is why only the clean chain is compared with g_k, and the failures are paid once in Lemma 3.
*Lemma 16.* (5.2) is a statement about four families of intervals; I checked it by hand and by 72000 random multi-scale configurations (`attack_52.py`, K = 3, 4, 6): the left side minus the first term minus u is at most K+0.04 (allowed K+3.5), and I_l(a) never meets I_a(b). The probabilistic part needs only P(U_ρ) ≤ Ca·exp(−cK/a²) with K = C_1a³, so L·P(U_ρ) ≤ 1.

### 3.4 Uniformity in j and ℓ, tiny δ_N

- *j:* it occurs only as starting point; all constants are independent of j. Pcov_j ≤ L and log R_j−log R_last ≤ L are used once per chain.
- *ℓ:* ℓ enters by (2.1), (2.2) (powers of b = 1+ℓ), Lemma 1 (factor b) and Lemma 3 (ℓ+3 per landing). Repeating Section 6 with b: absorption gives C(a³+b)²·a·b·kap·Lam, and the conditions "L ≥ C(ℓ)" are of the form L ≥ Cb^q; for smaller L the bound (2.3), which is polynomial in b and L, suffices. So C(ℓ) is at most a power of 1+ℓ. Almost maximal choices are fully covered: the Leja property is used only as h_t(x_t) ≤ ℓ.
- *Tiny δ_N:* log(1/δ_N) enters by Lam ≤ CL, d_i ≥ δ_N/A, the number ≤ CL of dyadic scales (Lemma 14), #Exc ≤ L, Pcov ≤ L, and the telescoping of log R. A and M are powers of L, so they grow with log(1/δ_N), and every condition (A ≥ 100M, ε = δ_N/(1000A), 16L ≤ M) holds for all δ_N. No step uses δ_N ≥ N^{−C}. If L > N, the theorem still holds (kap ≤ C log N), but then (6.1) with V ≤ N already gives the better bound C a³(N+L).

## 4. Consistency with known bounds, small N

- *Uniformly perfect K with superpolynomial growth* (Theorem 12, `AUDIT_U.md`): −log min_k(|w_n′(x_k)|/‖w_n‖) ≥ A log n for infinitely many n, for every A; no rate. Theorem 2 allows C log²n(loglog n+1)⁷. Compatible.
- *General K, quantitative lower bound* (Theorem 9 in `targets/leja-general-2/constructor_A2_lower.md`, there marked as not audited): the sharpest test, because B8 is a product L·log N. In that example, with J scales and m ≍ J^{1/2} rings per scale, L ≍ J log m and the depth is ≥ Jm ≍ J^{3/2}. So B8 is only compatible if log n is at least about J^{1/2}; the text there states only the upper bound log n ≤ C·J·log m. I computed the lower bound from the construction: an active circle at region i needs k·a ≥ 0.97·L_0·S′−J·L_0 (L_0 = 100 log m, a = C_1JL_0, S′ = Σ_{u≥D}u·X_{i+u}), so X_i ≥ (0.97S′−J)/C_1, and this recursion grows exponentially: log n ≥ 0.57·J/C_1^{1/2} (own calculation, heuristic at the level of the balance equation, and numerically). Hence B8 gives C·J²·polylog(J) against J^{3/2}: compatible. Consequences: for general K the exponent of l = log(en/d) lies between 3/2 and 2, and the factor log N in Theorem 1 cannot be replaced by a power of log L. This agrees with Remark 1 of the text.
- *Polynomial cases* (line, circles, convex polygons, smooth curves): D = O(log n), below the bound.
- *B7:* B8 is better for large n (one factor log n less, (loglog)⁷ instead of loglog); for moderate n B7 is smaller, so both can be kept.
- *Small N.* N = 2, 3: tested (Section 5) and read through. For the last node t = 1 (needed for D(0,1)): kap = 1, V = 1, no good nodes, D(0,1) = M_1−M_0 ≤ 0. For L ≤ C(ℓ) the theorem follows from (2.3), because L ≥ 10 and log N ≥ log 2 bound the right side from below. Theorem 2 needs n ≥ 3 only for loglog n+1 > 0.

## 5. Numerical tests

Own programs in `code_n162_B8_hostile/`. Evidence only; the text itself reports no numerical test.

- `test_B8.py`, `run_B8.py`: both chains (exact chain of B7 with ε = δ_N/(1000A), clean chain with fat targets) computed without simulation. The target discs are small against their distances, so hitting laws come from linear systems with self-energies log 1/d_i (relative error O(1/A)). Seven sets (circle, segment, Cantor dusts with ratios 3 and 20, random points, two sets accumulating at one point, one of them with real clusters), τ = 1, 0.3 (random choice), 0.05 (adversarial choice). Three choices of constants: those of the text (A = L³⁰, M = L²⁰); A = 2000, M = 20; A = 400, M = 4 with clusters. N = 2, 3, 12, 40, 48; 3402 runs. Largest left/right ratios (must be ≤ 1):
  Lemma 1: 0.31; Lemma 5 (4p_s/ψ_k): 0.31; Lemma 6 with its constant 2: 0.14; Prop. 8 with the constants of its proof: 0.04.
  Lemma 3 (with the exact non-clean term): right minus left ≥ 5.9 in all runs.
  Quantities that the text bounds by unspecified constants: E J ≤ 0.10·kap·a_1; E log(D/R) ≤ 0.33·a (Lemma 13); Cost ≤ 1.5·a·V (Prop. 9 allows C a³V).
- `closing.py`: Section 6 as an optimisation problem. D is maximised under (2.1), (2.2), (6.1), Prop. 8 and Hmax = ℓ+D+Lam with all constants equal to C_0 = 1 or 3, for L from 10⁴ to 10¹²⁸, kap = L or log L, ℓ = 0 or 30. max D/(a⁷·kap·L) stays bounded (for kap = L about 0.09 for C_0 = 1 and 7 to 9 for C_0 = 3, constant in L). So the algebra of the closing and the exponent 7 are right. (A first run in ordinary floating point showed "not bounded" at L = 10⁶⁴; this was overflow and disappeared with extended range.)

These tests see only small N. The parts that are asymptotic (Lemmas 7, 14, 15, 16) were checked by hand only.

## 6. Does it answer the question; novelty and credit

(1) The question of the sheet (polynomial growth for all uniformly perfect plane sets) is already answered (no, Theorem 12). B8 is the best general upper bound of the project: exp(C log²n(loglog n+1)⁷) for uniformly perfect K, and L·log N·(log L)⁷ for every infinite compact K. Open: the true order for uniformly perfect sets (between superpolynomial, infinitely often, and this bound), for general sets the exponent between 3/2 and 2, and polynomial growth for connected sets.

*Corollary for Λ_n without any hypothesis on K (own observation, short proof).* For every infinite compact K, diam K ≤ 1, and n ≥ 2, with δ_n and L as in Theorem 1 for N = n:
 log Λ_n ≤ C(ℓ)·L·log n·(log L)⁷.
Proof: if z ∈ K and |z−x_k| ≤ δ_n/n, then |w_n(z)/((z−x_k)w_n′(x_k))| = ∏_{i≠k}|1+(z−x_k)/(x_k−x_i)| ≤ (1+1/n)^{n−1} < e. If |z−x_k| > δ_n/n, this quotient is ≤ (n/δ_n)‖w_n‖_K/|w_n′(x_k)|. Sum over k and use Theorem 1. ∎
So Λ_n^{1/n} → 1 whenever log(1/δ_n)·log n·(log log(1/δ_n))⁷ = o(n) (n+1 points in a disc of radius 1 give δ_n ≤ Cn^{−1/2}, so L ≍ log(1/δ_n)), also for sets of capacity zero. V. Totik (J. Approx. Theory 287 (2023), after his theorem for positive capacity) writes: "We do not know if the same is true for sets of zero capacity." This is a partial answer; for sets with much smaller δ_n nothing follows.

(2) Three web searches today (two for B7, one for B8) found no bound of this kind; the known papers are Taylor–Totik, Andrievskii, Totik (Λ_n^{1/n} → 1 for positive capacity, no rate; I looked at the abstract and the introduction, because an automatically generated search summary wrongly attributed the bound exp(C log²n) to this paper), Andrievskii–Nazarov and Pouchol (real line). New as far as I can tell. Credit inside the project: isolated clusters and the neutral landing law come from B6, the exact chain and its identities from B7; new are the clean chain with radii R/L³⁰, the energy inequality on level sets (Lemma 6), and the covered length (Lemma 16).

## 7. Not checked, log

Not checked: Remark 2 of Section 7 (`constructor_B3.md`, `constructor_B4.md`), the lower bound of Theorem 9 itself (used only for the consistency test), the log of the constructor. B7 was audited by me separately; B8 depends on it. No explicit constants. The asymptotic lemmas (7, 14, 15, 16) were checked by hand; only the deterministic part of Lemma 16 was tested.
- 11:42 PT start; 11:47 first pass complete; until 11:55 second pass, tests, own derivations; final version 11:56.
