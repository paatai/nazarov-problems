Curated by Paata Ivanisvili

# Blind reconstruction A5 (level 1): `saw-maximal-paths-2`, problem N210, part 5, Statements L, L′, M, P

## 1. Verdicts

| Statement | Verdict | Level |
|---|---|---|
| **P** (places in high dimension) | **VALID**, complete proof (Section 3). The lower bound p ≥ 1/(2d) is not needed | 1 |
| **M** (places give exponentially many maximal paths; every d ≥ 2, p_c ≤ p < 1) | **VALID**, complete proof (Section 4) | 1 |
| **L** (d ≥ d_0, p_c ≤ p ≤ c_1 log d/d) | **VALID**, from P and M (Section 5) | 1 |
| **L′** (percolation form) | **VALID**, from L (Section 5) | 1 |

No correction to the statements is needed.

Statements file: `blind_statements_A5.md`, md5 149ddd8374ad888d44d6cdaffc73522d, opened 22 December 2026, 14:18 PT. The proofs were found by 14:22 PT; first version of this report 14:23 PT.
**Level 1.** Read: the statements file, the rules, `constructor_A_part4.md` (plane, critical case; allowed by the task) and `targets/saw-maximal-paths/AUDIT.md`; from earlier tasks I know the sheet N210. The hints file `blind_hints_A5.md` and the forbidden files were not opened. The proof of M follows the scheme of part 4 (exact surgery, multi-valued map, union bound over link sets), with changes for general d and for the new definition of a place; the proof of P is my own.

*Route.* P: at a given step (u,v) of an open path there are about √d nearly independent candidates for U, a 2×3 block next to the step. Each of them has only closed neighbours with probability ≥ d^{−1/5}. So a given step has no place with probability ≤ exp(−d^{1/5}). This is much smaller than every power of d, and a path of steps without places would give a long chain of such exceptional sites; a union bound over chains excludes this. M: opening U changes the longest fillings only at the step (u,v), so the places can be recovered from the new configuration; hence uniqueness of the longest fillings in most boxes has probability e^{−cn}, with c independent of the size K of the boxes, and this beats the number of the link sets for large K.

## 2. Conventions

|·|_1 and |·|_∞ are the norms, B(x,r) = {y : |y−x|_1 ≤ r}. A *unit vector* is one of ±e_1, …, ±e_d; its *axis* is the index. The neighbours of x are the 2d sites x+e. T is the set of values of w_0 with positive probability; for p ≥ p_c > 0 nothing has to be said about this. By an affine change of the weights, which does not change Π_n, the largest value is 1 and the smallest one is 0; let τ < 1 be the second largest value. (If p < 1, there are at least two values.) M_n is the maximal weight.

## 3. Statement P

**3.1 Good steps.** Let v = u+g be neighbours, and let e, f be unit vectors such that g, e, f have three different axes. Put
 U(u,v;e,f) = {u+e, v+e, u+e+f, v+e+f, u+e−f, v+e−f},
and let N(U) be the set of the sites, different from u and v, that are in U or have a neighbour in U. Then:
 (3.1) *u+e is the only neighbour of u in U, and v+e is the only neighbour of v in U. U is a 2×3 grid. So the paths from u to v with all other sites in U and at least one such site are: u, u+e, v+e, v, and the two paths u, u+e, u+e±f, v+e±f, v+e, v. The longest ones are the last two.*
 (3.2) *N(U) ⊂ B(u,4), and |N(U)| ≤ 6(2d+1).*
Let u, v be open. The step {u,v} is *good* if there are such e, f for which all sites of N(U(u,v;e,f)) are closed. (This is symmetric in u and v.) If B(u,4) ⊂ b\*, then the set U of a good step has all properties required in (Pl).

**Lemma 1.** *There are absolute constants c_1 > 0 and d_0 such that for d ≥ d_0 and p ≤ c_1 log d/d, and for all neighbours u, v, P({u,v} is not good | u, v open) ≤ exp(−d^{1/5}).*
*Proof.* Let J = ⌊√d⌋, and choose unit vectors e_1, …, e_J, f_1, …, f_J on 2J different axes, all different from the axis of g. Let N_j = N(U(u,v;e_j,f_j)).
 (a) *N_i ∩ N_j ⊂ {u+e_i+e_j, v+e_i+e_j} for i ≠ j.* Let x be in the intersection. Then
 x−u = αg + e_i + βf_i + η = α′g + e_j + β′f_j + η′, α, α′ ∈ {0,1}, β, β′ ∈ {−1,0,1}, η, η′ zero or unit vectors.
 Compare the coordinates on the two axes of e_i, f_i: (1,β) + (part of η) = (part of η′). Compare those on the axes of e_j, f_j: (part of η) = (1,β′) + (part of η′). If η has no part on the axes of e_i, f_i, then (1,β) is the part of η′, so β = 0 and η′ = e_i. Then η′ has no part on the axes of e_j, f_j, so β′ = 0, η = e_j, and x = u+αg+e_i+e_j. If η has a part on the axes of e_i, f_i, then it has none on those of e_j, f_j. So (1,β′)+(part of η′) = 0, i.e. β′ = 0, η′ = −e_j, and x = u+α′g is u or v. This is excluded.
 (b) Let Z = {u+e_i+e_j, v+e_i+e_j : i < j}. It has at most J² sites. By (a) each of them lies in at most two of the sets N_j, and the sets N_j∖Z are pairwise disjoint. None of these sets contains u or v; so they are independent of the condition.
 (c) Let Y be the number of open sites in Z, k = ⌈J/4⌉. Then P(Y ≥ k) ≤ binom(J²,k)p^k ≤ (eJ²p/k)^k ≤ (4eJp)^k ≤ e^{−J/4} for d ≥ d_0, because Jp ≤ c_1 d^{−1/2} log d.
 (d) If Y < J/4, then at least J−2Y ≥ J/2 of the sets N_j contain no open site of Z. Given the configuration on Z, the sets N_j∖Z are closed independently of each other, each one with probability ≥ (1−p)^{6(2d+1)} ≥ e^{−26dp} ≥ d^{−26c_1}. Take c_1 = 1/130. So the probability that no j has a completely closed N_j is at most e^{−J/4} + (1−d^{−1/5})^{J/2} ≤ e^{−J/4} + exp(−d^{−1/5}J/2) ≤ exp(−d^{1/5}) for d ≥ d_0. ∎

**3.2 Proof of Statement P.** Call a site u *bad* if it is open and has an open neighbour v such that {u,v} is not good. By Lemma 1 P(u is bad) ≤ q := 2d·exp(−d^{1/5}). The event depends only on the configuration in B(u,4). So for sites with mutual distances |x−y|_1 > 8 these events are independent. Let Δ = |B(0,9)| ≤ (2d+1)^9 and let d_0 be so large that 2eΔq ≤ 1.
Suppose that b does not have (Pl). Then there is a path s that starts and ends outside b\*, visits b, is open in b\*, and has no step (u,v) with a set U as in (Pl). Let z be a site of s in b. Follow s from z on: z = s_a, s_{a+1}, …, and let c be the largest index such that B(s_k,4) ⊂ b\* for a ≤ k ≤ c. As s leaves b\*, whose complement has |·|_∞-distance > 4M from b, c exists and |s_c−z|_∞ ≥ 4M−5. For a ≤ k ≤ c the sites s_k and s_{k+1} are in b\*, so they are open, and the step {s_k,s_{k+1}} is not good by 3.1. So **s_a, …, s_c are bad.**
Put x_0 = z, and let x_{j+1} be the first of the sites s_a, …, s_c that has |·|_1-distance > 8 from x_0, …, x_j; stop when there is none. We get X = {x_0, …, x_m}. The site before x_{j+1} on s has distance ≤ 8 from some x_i, i ≤ j; so |x_{j+1}−x_i|_1 ≤ 9. Hence X is connected in the graph 𝒢 in which two sites are joined if their distance is ≤ 9. As s_c has distance ≤ 8 from X, 4M−5 ≤ 9m+8, so m ≥ m_M := (4M−13)/9.
In a graph with degrees < Δ there are at most (eΔ)^k connected sets of k vertices that contain a given vertex. All sites of X are bad, and their mutual distances are > 8. So
 P(b does not have (Pl)) ≤ M^d Σ_{k ≥ m_M+1} (eΔq)^k ≤ 2M^d·2^{−m_M} → 0 as M → ∞. ∎

## 4. Statement M

Let p_c ≤ p < 1. C_d denotes constants that depend only on d. For M-boxes b, b\* is as in the statement; (Pl) for b depends only on the open sites in b\*.

**4.1 Lemma 2 (maximal paths are almost open).** *For every ε > 0 there is c > 0 with P(some s ∈ Π_n has more than εn closed sites) ≤ e^{−cn} for large n.*
*Proof.* If such an s exists, then M_n ≤ n−(1−τ)εn. *Let p > p_c.* M_n is at least the maximal number of open sites on a path with n sites from 0. So by the first known fact the probability is at most (1−θ(p))^{(1−τ)εn−1}, and θ(p) > 0. *Let p = p_c.* Let p′ ∈ (p_c,1), let U_x be independent and uniform on [0,1], and let x be open if U_x ≤ p, p′-open if U_x ≤ p′. By the first known fact for p′, with probability tending to 1 there is a path with n sites from 0 that has at least n−√n p′-open sites. Choose such a path as a function of the set of the p′-open sites. Given this set, each of its p′-open sites is open with probability p/p′. So E M_n ≥ (p/p′)(n−√n)(1−o(1)). As p′ ↓ p_c = p is arbitrary, E M_n/n → 1. By the second known fact P(M_n ≤ n−(1−τ)εn) ≤ e^{−cn}. ∎

**4.2 Fillings.** Let Q be a box and s a path with no end in Q. The *strands* of s in Q are the maximal blocks of consecutive sites of s in Q; the *link set* L_Q(s) is the set of the pairs {first site, last site} of the strands (x = y is allowed). An *open filling* of a link set L in Q is a family of disjoint open paths in Q which join the pairs of L (for a pair {x,x} the path is x). Its size is the number of its sites.

**Lemma 3 (the end of the path pays).** *Let s ∈ Π_n, and let Q_1, …, Q_m be disjoint boxes of side K that contain no end of s, in which s is open, and in which L_{Q_j}(s) has an open filling of at least the same size as the family of the strands of s, and different from it. Then N_n ≥ 2^{m′}, m′ = ⌊m/(2K^d)⌋.*
*Proof.* At most K^dm′ ≤ m/2 of the boxes contain one of the last K^dm′ sites of s. Choose m′ others. For a subset A of these replace the strands in the boxes of A by the other fillings. The result is a path from 0 with n+g sites, 0 ≤ g ≤ K^dm′, and with the weight W(s)+g, because all changed sites are open. Its last K^dm′ sites are those of s. Remove the last g sites. The weight is at least W(s), so the new path is in Π_n. In the boxes of A it differs from s, in the other ones it does not. So different A give different paths. ∎

**4.3 Exact surgery.** Let r be an open filling in Q, and let b\* ⊂ Q. A *place* of r in b\* is a step (u,v) of r with a set U as in (Pl). Then U is closed, and u, v are the only open sites of Q that have a neighbour in U (all neighbours of U are in b\*). The *surgery* at the place opens all sites of U. A *passage* is a path from u to v with at least one further site and all further sites in U. Let γ ≥ 1 be the number of sites in U of the longest passages.

**Lemma 4.** *Let r be the unique longest open filling of L in Q, and let (u_a,v_a;U_a), a = 1, …, m, be places of r in disjoint cubes b_a\* ⊂ Q. After the surgeries at all of them the longest open fillings of L are exactly the fillings that one gets from r if for each a the step (u_a,v_a) is replaced by one of the longest passages through U_a.*
*Proof.* Let t be an open filling of L after the surgeries. The sites that occur in L were open before, so they are not in the sets U_a. Sites of U_a have neighbours only in b_a\*, so no neighbours in the other sets U_{a′}. So each maximal block of t in U_a comes from one of u_a, v_a and goes to the other one. There is at most one such block, because two of them would form a closed circuit. So t contains no block in U_a, or exactly one passage. Replace each passage by the step (u_a,v_a). All sites are then open in the old configuration, and we get an old open filling t′ of L. So |t| ≤ |t′|+Σγ_a ≤ |r|+Σγ_a, with equality if and only if t′ = r, every U_a is used, and every passage is a longest one. As r contains the steps (u_a,v_a) and no site of the sets U_a, these fillings exist. ∎

**4.4 Lemma 5 (uniqueness is unlikely).** *Let Q_1, …, Q_v be disjoint boxes that are unions of M-boxes, L_a a link set in Q_a, N ≥ 1. Let Ω be the event that for every a the longest open filling r_a of L_a in Q_a exists and is unique, and that there are N M-boxes b with pairwise disjoint b\*, each b\* contained in one of the Q_a, such that r_a has a place in b\*. Then P(Ω) ≤ e^{1−c_MN}, where c_M > 0 depends only on d, p, M.*
*Proof.* Consider the configurations (open/closed) in ∪Q_a. For ω ∈ Ω fix N such M-boxes and one place in each b\*. For a set S of m of them let ω^S be the configuration after the surgeries.
 (i) There are binom(N,m) ≥ (N/m)^m sets S. (ii) P(ω) ≤ C^mP(ω^S), C = max(1,(1−p)/p)^{(9M)^d}, because at most (9M)^d sites are opened at each place.
 (iii) *A configuration ω′ is ω^S for at most C′^m pairs (ω,S), |S| = m.* The set of the longest open fillings of the L_a for ω′ depends only on ω′. By Lemma 4 a step that belongs to some but not to all of them has both ends in some U_a ∪ {u_a,v_a}, and for each place in S there is such a step: two different longest passages differ in a step, and each step of a passage has an end in U_a. Let ℳ be the set of the M-boxes that contain an end of such a step. ℳ lies in the union of the m cubes b\* of S, so |ℳ| ≤ 9^dm, and each of these cubes contains an element of ℳ. Choose one for each cube (at most 2^{9^dm} sets), and then the box b in the middle of the cube (at most 9^d possibilities for each). So there are at most (9^d2^{9^d})^m possible sets of the m boxes b. Outside the cubes b\* we have ω = ω′; inside there are at most 2^{(9M)^dm} possibilities. And ω together with the set of the boxes b determines S.
 By (i)–(iii) P(Ω)(N/m)^m ≤ (CC′)^m. Take m = ⌊N/(eCC′)⌋ (for m = 0 there is nothing to prove). ∎

**4.5 Proof of Statement M.** *Constants:* π > 0 with 4edπ^{1/(8·17^d)} ≤ ½; then M such that (Pl) has probability ≥ 1−π; then K, a large multiple of M; then ε = ρ = 1/(40K^d); then n large. Two boxes with index difference ≥ 9 in one coordinate have disjoint b\*; so every b\* meets b′\* for at most 17^d boxes b′.

*Step 1.* For s ∈ Π_n let V_M be the set of the M-boxes visited by s, v = |V_M| ≥ n/M^d. It contains the box of 0, and it is connected through common sides. There are at most (2de)^v such sets. If at least v/8 of the boxes in such a set do not have (Pl), then at least v/(8·17^d) of these have pairwise disjoint b\*, and for these the events are independent. So the probability that this occurs for some such set with v ≥ n/M^d is at most Σ_v (2de)^v2^vπ^{v/(8·17^d)} ≤ 2·2^{−n/M^d}. We exclude this event and the event of Lemma 2.

*Step 2 (partition).* There are (K/M)^d partitions of Z^d into K-boxes that consist of M-boxes. A step of s between two M-boxes joins two different K-boxes for a proportion M/K of these partitions. For a given b, b\* is not contained in a K-box for a proportion ≤ 8dM/K. So there is a partition for which s has at most k_0 := 3nM/K steps between different K-boxes and at most (24dM/K)v boxes b ∈ V_M have b\* not contained in a K-box. Fix it. Let V_K be the set of the K-boxes visited by s, |V_K| ≤ k_0+1. Let V″ be the set of the Q ∈ V_K that contain no end of s, in which s is open, and in which the strands of s are the unique longest open filling of L_Q(s). Let I be the set of the Q ∈ V_K that contain no end of s, in which s is open, and in which there is another open filling of L_Q(s) of at least the same size. The other boxes in V_K contain an end or a closed site of s; by Lemma 2 there are at most εn+2 of them.

*Step 3. With probability ≥ 1−e^{−cn} every s ∈ Π_n has |I| ≥ ρn (or belongs to the excluded events).* Let |I| < ρn. The boxes of V_K∖V″ contain at most (K/M)^d((ε+ρ)n+2) ≤ n/(20M^d)+2(K/M)^d ≤ v/16 boxes of V_M. For K ≥ 384dM at most v/16 of the b ∈ V_M have b\* not contained in a K-box. So at least (1−⅛−⅛)v = ¾v of the b ∈ V_M have (Pl) and b\* ⊂ Q for some Q ∈ V″. Among them there are N = ⌈n/(2·17^dM^d)⌉ with pairwise disjoint b\*. For such b and Q the path s starts and ends outside b\*, visits b and is open in b\*. So by (Pl) it has a step (u,v) with a set U; u and v are in b\*, so the family of the strands of s in Q, which is the unique longest open filling of L_Q(s), has a place in b\*. So the event Ω of Lemma 5 occurs for the boxes Q ∈ V″, the link sets L_Q(s) and this N. For given data its probability is at most e^{1−c_MN}.
 *Number of data.* The data are the partition ((K/M)^d possibilities), V_K (a connected set with at most k_0+1 elements that contains the box of 0), V″ ⊂ V_K, and the link sets. Each strand in a box of V″ begins with a step between K-boxes, so there are at most k_0 strands; each pair consists of two of the at most 2dK^{d−1} boundary sites of its box; the numbers of the strands in the boxes have at most 2^{2k_0+2} possible values. So the number of data is at most (K/M)^d·(4de)^{k_0+2}·2^{k_0+1}·2^{2k_0+2}·(2dK^{d−1})^{2k_0} ≤ exp(C_d n(M/K) log K) for large K and n.
 c_M does not depend on K. So we can choose K with C_d(M/K) log K ≤ c_M/(4·17^dM^d). Then the union bound over the data gives at most e·exp(−c_Mn/(4·17^dM^d)).

*Step 4.* If |I| ≥ ρn, then Lemma 3 gives N_n ≥ 2^{⌊ρn/(2K^d)⌋}. This proves Statement M. ∎

## 5. Statements L and L′

**L.** Let c_1, d_0 be as in Section 3 and p_c ≤ p ≤ c_1 log d/d (< 1). By Statement P the probability of (Pl) tends to 1 as M → ∞. So the hypothesis of Statement M holds, and M gives L. ∎ (p_c^site(Z^d) ≥ 1/(2d−1) > 1/(2d), so the lower bound for p in P is satisfied. If c_1 log d/d < p_c, there is nothing to prove; as p_c = (1+o(1))/(2d), this does not happen for large d.)

**L′.** Let w be the indicator of the open sites. If there is an open path with n sites from 0, then Π_n is the set of these paths. So {1 ≤ N_n ≤ 2^{δn}} is contained in the event of Statement L for this law. ∎

## 6. Remarks

1. In P only an upper bound for p is used; the proof gives (Pl) for all p ≤ c_1 log d/d.
2. Constants. The proof of Lemma 1 needs 26c_1 < ½. With J = ⌊d/(C log d)⌋, C large, instead of ⌊√d⌋ the same proof gives P for every c_1 < 1/12, because one block needs only 12d+6 closed sites and because q only has to be small against every power of d. In the same way P holds for p ≤ C/d with any fixed C, if d ≥ d_0(C). For p = c log d/d with c > ½ a given site has typically no neighbour whose other neighbours are all closed; so places that consist of new sites next to a step disappear there.
3. With the case p < p_c (target `saw-maximal-paths-3`, Statement S3) one gets for d ≥ d_0 the conjecture for all laws with P(w_0 = max) ≤ c_1 log d/d.
4. In M the assumption p ≥ p_c is used only for E M_n/n → 1 (Lemma 2).
5. As U is closed and has no other open neighbours, the surgery only opens sites. In part 4 a segment of the path had to be closed, too.

## 7. Tests (evidence only; no program is used in the proofs)

`code_blind_A5/tests.py`, results in `code_blind_A5/outputs.txt`.
- *Lemma 1 (a) and (3.1)* by enumeration for d = 7, 9 (all pairs of blocks, several signs) and d = 3, 4, 5: N_i∩N_j consists exactly of u+e_i+e_j and v+e_i+e_j; the passages of a block have 2, 4, 4 sites.
- *Good steps* by simulation (all blocks at a step). p = 1/(2d): not good in 244, 79, 1, 0 of 400 samples for d = 10, 20, 40, 80 and in 0 of 100 for d = 120. p = 0.1 log d/d: 2, 0, 0, 0 of 400 and 0 of 100. p = 0.2 log d/d: about 204, 241, 276, 291 of 400 and 74 of 100; this is expected, because the mean number of good blocks is about 2d²·d^{−2.4} there. So the bound c_1 has to be small; the lemma is not claimed for c = 0.2.
- *Exact surgery (Lemma 4) and recovery* by complete enumeration of all open fillings in small boxes of Z^2 and Z^3: 396 configurations with places (46 of them with 2 or 3 places), and 1500 configurations in an earlier run; the longest fillings after the surgery were always exactly those of Lemma 4, and the steps that belong to some but not to all of them always marked exactly the opened places. Configurations with a too long search were skipped (611 of 5341 tried).

## 8. Literature (one search, 14:27 PT, after the first version was on file)

No text of this project appeared. Lacoin (arXiv:1203.6051; arXiv:1212.4641, high dimension) studies the growth rate of the number of open self-avoiding paths on the infinite cluster; there is no estimate for the probability that there are few, but not zero, such paths, and nothing on maximal paths. I found no published proof of L, L′, M or P. The search was very short.
Used facts: the two known facts named in the statements file; p_c^site(Z^d) ≥ 1/(2d−1); at most (eΔ)^k connected sets with k vertices contain a given vertex of a graph with degrees ≤ Δ.

## 9. Files

`code_blind_A5/tests.py`, `code_blind_A5/outputs.txt`.

Final version: 22 December 2026, 14:34 PT.
