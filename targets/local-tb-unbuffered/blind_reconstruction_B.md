Curated by Paata Ivanisvili

# Blind reconstruction B (negative part): local Tb without buffer, 1/p + 1/q > d/(d-1)

Version 1, 22 December 2026 (PT). Input: `blind_statements_A.md`, `blind_statements_B.md`; `blind_hints_B.md` opened at 01:34 PT after about one hour on Claim A (level 2). Source paper read: arXiv:1206.0907 (HN below; numbers of the arXiv version). Additional questions E and F received at 01:46 PT.

## 0. Verdicts

| Claim | Verdict | Level | Where |
|---|---|---|---|
| A (p, q in (1,2), 1/p+1/q > d/(d-1)) | NOT RECONSTRUCTED: neither proved nor refuted | 2 | Section 1 |
| B (all exponents) | NOT RECONSTRUCTED (contains A) | 2 | – |
| C (all cubes) | not attempted | – | – |
| D (truncations) | TRUE for 1/p + 1/q <= 1, with proof; for 1/p + 1/q > 1 not decided | 1 | Section 3 |
| E (one operator) | follows from Claim A (or B), with complete proof of the implication | 1 | Section 4 |
| F ((s,s)-systems, s < 2) | not decided; for s >= 2 they do control the norm; the simplest martingale model cannot give a counterexample (Proposition 1) | 1 | Sections 2, 5 |

## Disclosure
1. *Before this task.* On 21 December 2026, about 23:50 PT, while recording problems N051 and N052, I opened `targets/local-tb-unbuffered/AUDIT.md` as a model for the format (version of 23:43 PT, read completely), and a search across all targets showed me the errata section of `constructor_A.md` of this target. I had also read the entries of N049 in `PROGRESS.md` and in the index. So I knew the positive range (d <= 2: all exponents; d >= 3: 1/p + 1/q <= d/(d-1)), the route of the positive proof (a cut-off that is constant where b_Q is concentrated, then HN Theorem 2.10; for truncations HN Theorem 2.13), the statement that this route stops at d/(d-1), and one example of a rank-one kernel. Nothing about Claims A–C was in these texts. The answer to D in Section 3 does not use this knowledge; for 1/p + 1/q > 1 I give no answer, because I cannot separate it from what I had read.
2. *Hints.* `blind_hints_B.md` was opened at 01:34 PT, when I had found no mechanism for a large norm. What I had by then (needles of profile |x'|^{-a}, x' in R^{d-1}; two needles that meet head-on at a common face have an infinite interaction exactly for 1/p + 1/q > d/(d-1)) is contained in the hints.

## 1. Claim A: what is missing
The hints reduce Claim A to two steps: (1) an operator T_0 with a large norm and mean-one functions b_Q with b_Q, T_0 b_Q bounded in L^s-average, s < 2; (2) a correction at very small scales that carries the surplus T_0 b_Q out of Q along chains of small balls. I could not find T_0. What I can say about step 1:

- By HN Theorem 2.13, any T_0 with such systems and a large norm must have some Q for which T_0 b_Q is controlled but the maximal truncations of T_0 b_Q are not. In a dyadic model: the partial sums A_n = sum_{k <= n} (levels up to n of T_0 b) must be large on a big part of Q, although the final sum is bounded in L^s.
- For s >= 2 no such T_0 exists (Section 5). So the mechanism must use heavy tails of b_Q, T_0 b_Q, b'_Q, T_0* b'_Q at common places. A pairing argument makes this precise as a heuristic: if T_0 u = K on Q with u of mean zero, and T_0* h is controlled, then K|Q| is a sum of pairings of L^s-functions; on the set where all averages are at most N these contribute O(N^2), and on the rare cubes R with averages about N they contribute up to N^{2-s} times the corresponding constant K_R of R. For s = 2 this closes; for s < 2 a chain of nested rare cubes could let K grow. I did not turn this into a construction.
- *Martingale paraproducts are excluded* (Proposition 1): if T_0 b = sum_k (E_{k-1} b) dW_k with a martingale W with bounded increments, then (s,s)-systems on all cubes, for one s > 1, already bound the BMO norm of W. So if hint 1 is read with W a martingale ("sum of g dW"), it cannot work, whatever s > 1 is. Drift terms, or the adjoint paraproduct, are needed.
- Numerical experiments with several other martingale models (Section 6; evidence only) showed the L^s constants growing at the same rate for s = 1.5 as for s = 2.

## 2. Proposition 1: martingale paraproducts
**Proposition 1.** Let s in (1,2], let (F_k)_{0<=k<=N} be the dyadic filtration of a cube Q_0 obtained by successive halvings, and W = sum_{k=1}^N rho_k with E_{k-1} rho_k = 0, |rho_k| <= 1. Suppose that for every atom R of F_j, 0 <= j < N, there is h_R in L^s(R) with E_R h_R = 1, E_R|h_R|^s <= C^s and E_R|sum_{k>j} rho_k E_{k-1}h_R|^s <= C^s. Then E_R sum_{k>j} rho_k^2 <= C'(C,s) for all R, i.e. W is in dyadic BMO with a norm that depends only on C and s.

*Proof.* Since every atom is halved and E_{k-1}rho_k = 0, |rho_k| = r_{k-1} with r_{k-1} F_{k-1}-measurable. Fix R in F_j, h = h_R, h_k = E_k h, h* = sup_k |h_k|. By Doob, E_R(h*)^s <= C_2^s; by Burkholder–Davis–Gundy, S^2 = sum_{k>j} r_{k-1}^2 h_{k-1}^2 satisfies E_R S^s <= C_1^s.
Let K >= 1 and let sigma be the first n with e_n := sum_{j<k<=n} r_{k-1}^2 >= K (sigma = infinity if there is none); put e = e_{min(sigma,N)}, so e <= K+1. The event {k <= sigma} depends only on e_{k-1}, which is F_{k-2}-measurable. So
E_R sum_{k<=sigma} r_{k-1}^2 h_{k-1} = E_R[h e] >= K - C - K C P_R(sigma = infinity)^{1/s'},
because |e - K| <= 1 on {sigma < infinity} and 0 <= K - e <= K otherwise. Suppose P_R(sigma = infinity) <= eta with C eta^{1/s'} <= 1/2; then the right side is at least K/2 - C.
Now split the left side by the size of h_{k-1}. Where h_{k-1} < 1/4 it is at most (K+1)/4. Where h_{k-1} > H it is at most E_R[e h* 1_{h*>H}] <= (K+1)H^{1-s}C_2^s <= (K+1)/8 for H = H(C,s). Where 1/4 <= h_{k-1} <= H it is at most H E_R min(16 S^2, K+1) <= H 4^s C_1^s (K+1)^{1-s/2}, since min(a,b) <= a^{s/2} b^{1-s/2}. Together
K/2 - C <= 3(K+1)/8 + C_3 (K+1)^{1-s/2},
which fails for K >= K_0(C,s). So for K = K_0: P_R(sum_{k>j} r_{k-1}^2 >= K) <= 1 - eta for *every* atom R, with eta = eta(C,s) > 0. Iterate from the atoms where sigma < infinity (each step adds at most K+1): P_R(sum_{k>j} r_{k-1}^2 >= m(K+1)) <= (1-eta)^m. Hence E_R sum_{k>j} rho_k^2 <= (K+1)/eta. QED

The same holds for the adjoint, i.e. if T_0* is such a paraproduct. The role of s < 2 in the proof is the exponent 1 - s/2 < 1; it does not become critical at s = 2.

## 3. Side question D
**Proposition 2.** Let K be a standard kernel, not necessarily bounded, and let p, q in (1,infty), 1/p + 1/q <= 1. Suppose that for every delta > 0 the truncation T_delta has a (p,q')-accretive system and (T_delta)* a (q,p')-accretive system (not buffered), with constants independent of delta (the systems may depend on delta). Then ||T_delta||_{2->2} <= C with C independent of delta.

*Proof.* Let chi in C^infty(R), chi = 0 on (-infty,1], chi = 1 on [2,infty), K^delta(x,y) = chi(|x-y|/delta)K(x,y), and S the operator with kernel K^delta. K^delta is bounded by C delta^{-d}, and it is a standard kernel with constants independent of delta: chi(|x-y|/delta) varies only where delta <= |x-y| <= 2 delta, with gradient at most C/delta <= 2C/|x-y|. The difference E = T_delta - S has a kernel bounded by C delta^{-d} and supported in |x-y| <= 2delta, so |E f| <= C Mf and |E* f| <= C Mf. In particular ||E||_{2->2} <= C.
Since 1/p + 1/q <= 1, p >= q' and q >= p'. For the test function b_Q of T_delta, by Hölder on Q and the maximal theorem in L^p,
||1_Q E b_Q||_{q'} <= C|Q|^{1/q' - 1/p}||M b_Q||_p <= C|Q|^{1/q'}.
So S has a (p,q')-accretive system, and in the same way S* has a (q,p')-accretive system, with uniform constants. They are automatically buffered: for x in 2Q \ Q, |S b_Q(x)| <= C int_Q |b_Q(y)||x-y|^{-d}dy, and HN Remark 2.11 (Hardy's inequality on L^{q'}, q' in (1,infty)) gives ||1_{2Q\Q} S b_Q||_{q'} <= C||b_Q||_{q'} <= C|Q|^{1/q'}. HN Theorem 2.10 (buffered (p,q')- and (q,p')-systems for an operator with a qualitatively bounded standard kernel imply an L^2 bound that depends only on the constants) gives ||S||_{2->2} <= C. QED

*For 1/p + 1/q > 1* the proof breaks at one point only: 1_Q E b_Q is bounded in L^p-average, not in L^{q'}-average, and E b_Q can be large in L^{q'} near spikes of b_Q of width delta. If the same functions b_Q serve T_t for all t in [delta, 2delta], then S b_Q = int chi'(t) T_{delta t} b_Q dt is bounded in L^{q'}-average on Q, and D follows from the unbuffered theorem for S wherever that theorem holds. In the general form of the question I have no answer.

## 4. Question E: one operator
**Proposition 3.** Let d >= 3 and suppose that Claim A holds for (d,p,q) with the constant C* (or Claim B, for exponents outside (1,2)). Then there is one kernel K in C^infty(R^d x R^d), |K| <= min(1, C*|x-y|^{-d}), |grad_x K| + |grad_y K| <= C*|x-y|^{-d-1}, such that T has a (p,q')-accretive and T* a (q,p')-accretive system on the dyadic cubes (unbuffered), with constants max(C*,2), but T is not bounded on L^2.

*Proof.* Let K_n be the kernel of Claim A with Lambda = n. A dilation x -> 2^{-m}x with an integer m maps dyadic cubes to dyadic cubes, and K_n -> 2^{-md}K_n(2^{-m}x, 2^{-m}y) preserves the kernel constants, the operator norm and the normalized conditions on the test functions. So we may assume |K_n| <= 1, supp K_n in B(0,2^{M_n})^2 with integers M_n >= 1.
Choose integers L_n with L_n >= M_n + 3 and L_m >= max_{n<m} M_n + m + 3, and v_n in 2^{L_n} Z^d such that dist(U_m, U_n) >= 2^{L_m + 1} sqrt(d) for n < m, where U_n = v_n + [-2^{M_n}, 2^{M_n})^d. Let K^{(n)}(x,y) = K_n(x - v_n, y - v_n), K = sum K^{(n)}. The supports lie in the pairwise disjoint sets U_n x U_n, and every compact set meets finitely many of them. So K is smooth with the stated bounds, and ||T||_{2->2} >= sup_n ||T_n|| = infinity.
Each U_n is the union of 2^d dyadic cubes V_{n,i} of side 2^{M_n} with the common vertex v_n. If Q is dyadic with side at most 2^{M_n} and meets U_n, then Q is contained in one V_{n,i}.
*Cubes in some V_{n,i}.* Translate the test functions of T_n; translation by v_n maps dyadic subcubes of V_{n,i} to dyadic cubes. Since they live in U_n, T b_Q = T_n b_Q and T* b_Q = T_n* b_Q, and the constants are C*.
*All other dyadic cubes Q*, side 2^k. Put b_Q = c_Q 1_{Q \ union U_n} with mean 1. Then T b_Q = T* b_Q = 0, because K vanishes unless x and y lie in one U_n. It remains to see that c_Q <= 2. Let Q meet U_n; then k > M_n, so Q intersects U_n in a union of cubes V_{n,i}. If k < L_n, v_n is a vertex of dyadic cubes of side 2^k, so Q contains at most one of them and |Q intersect U_n| <= 2^{-d}|Q|. If k >= L_n, |Q intersect U_n| <= 2^{(M_n + 1 - k)d}|Q| <= 4^{-d}|Q|. Let m be the largest index with Q intersect U_m nonempty. For n < m also Q intersect U_n nonempty implies 2^k sqrt(d) >= dist(U_m,U_n), so k > L_m, and |Q intersect U_n| <= 2^{(M_n + 1 - L_m)d}|Q| <= 2^{-(m+2)d}|Q|. Altogether |Q intersect union U_n| <= (2^{-d} + 2^{-2d})|Q| <= |Q|/2 for d >= 3. QED

So Question E has the same answer as Claim A (or B).

## 5. Question F
*For s >= 2 the answer is no* (the norm is controlled): with p = q = s, 1/p + 1/q <= 1 and T b_Q in L^s-average is in L^{q'}-average, because q' = s' <= s; the systems are automatically buffered by Hardy's inequality, and HN Theorem 2.10 applies. So s = 2 is the only possible threshold.
*For 1 < s < 2* I found neither a proof that (s,s)-systems control the norm nor a counterexample. Claim F for s < 2 is exactly step 1 of the hints, and Section 1 describes what is known about it. In dimension one, T_0 may be taken as a dyadic model; the passage to smooth kernels would be a separate step.

## 6. Numerical experiments (evidence only, no proof uses them)
`code_blind_B/value_iteration.py`: T_0 = sum_k eps_{k-1}E_{k-1} (random walk W, no stopping); the best L^s-cost for a node grows like n^{s/4} in the depth n, for s = 1.5 and s = 2. `code_blind_B/stopped_game.py`: the same with W stopped at |W| = L; the cost grows with L (s = 1.5: 5.4, 9.9, 18.2 for L = 3, 5, 8). `code_blind_B/automaton_search.py`: random search over models with 3 or 4 types of nodes, for T and T* at once (no hit with bounded constants and growing norm so far).
