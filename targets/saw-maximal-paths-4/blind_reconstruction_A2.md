Curated by Paata Ivanisvili

# Blind reconstruction of `blind_statements_A2.md` (N210, every dimension, top value with probability close to 1)

**Level 1.** Final version, 22 December 2026, 14:03 PT (start 13:33 PT, first version 13:49 PT). The hints were not opened.

*What was read.* The rules, `blind_statements_A2.md` (md5 031bdd74…), and in `targets/saw-maximal-paths` the lines that state S14' (`AUDIT.md` lines 47–56 and 63–75, `audit_hostile.md` lines 205–213, `blind_reconstruction_C.md` lines 1–40) and the single lines found by a search for "3.3". There is no "Lemma 3.3" by that name in that folder; it was not needed. Nothing else in the target folder was opened. Earlier today I was the auditor of parts 1 and 2 of `targets/saw-maximal-paths-2`; I did not open these files for this task.

## Verdicts

| Statement | Verdict | Where |
|---|---|---|
| 1 (few open paths of n sites, but at least one: exponentially unlikely) | **VALID**, full proof | Sections 4–7 |
| 2 (maximal paths for finitely valued weights) | **VALID**, full proof from Statement 1 and the van den Berg–Kesten inequality; it also follows from S14' as a black box | Section 8 |
| 3 (exact surgery) | **VALID**, full proof | Section 3 |
| 4 (no large empty ball next to a rigid path) | **VALID**, full proof | Section 2 |
| 5 (a loop below the lowest site) | **VALID**, full proof | Section 1 |

No hypothesis had to be changed. My proof of Statement 1 uses Statements 4 and 5, but not Statement 3; it uses a global version of the same contraction argument (Lemma 6.1).

**Route for Statement 1.** (1) Look at the cubes q_w of a fixed large side that a path s visits. Either many unvisited cubes are next to visited ones, or the visited set has a small boundary. There are few sets with a small boundary, so in the second case s visits many cubes in which a small central cube is closed and all other sites are open. In the first case most of the unvisited cubes have few closed sites around them, if q is small. This holds for all paths at once, by a union bound over the sets of visited cubes (Lemma 5.1). (2) At each such place Statement 4 gives a local change of s with open sites, or else s comes close to the closed central cube and Statement 5 gives a step {y,z} and a set U below it. (3) If s is a longest open path from 0, opening U and closing the other neighbours of U increases the largest number of sites by exactly |U|. Deleting U from a new longest path gives an old one, and U can be inserted into s in at least two ways. Doing this at εn places out of cn gives a map with few preimages, and the event has probability at most (Cε)^{εn}. (4) If there are open paths with (1+η)n sites, the same is done with such a path; the few paths with n sites that can be prolonged play the role of the longest paths.

**Notation.** |·| maximum norm, |·|₂ Euclidean norm, |·|₁ sum norm. For a finite set U of sites, N(U) is the set of the sites outside U that have a neighbour in U. For a path s, |s| is the number of its sites; "s" also denotes the set of its sites.

---

## 1. Statement 5

Let 𝒮 be the set of the sites x of s with x₁ > t and |x'| ≤ t. It is finite and contains y₀. Let y ∈ 𝒮 minimise f on 𝒮. Then f(y) ≤ f(y₀) ≤ t+C and y₁ ≥ t+1. Hence y₁ ≤ t+C and |y'|₁ ≤ 4(t+C−y₁) ≤ 4C−4; in particular |y'| ≤ 4C. So y is not an end of s, and it has two path neighbours.

**(1.1)** *Every site x with f(x) < f(y), |x'| ≤ t and x₁ ≥ −t is not in s.* If x₁ > t, this is the minimality of y; if −t ≤ x₁ ≤ t, then x ∈ [−t,t]^d.

*The step.* The site y−e₁ satisfies (1.1), so it is not in s. So at most one of the two path neighbours of y is y+e₁ (the other vertical neighbour is excluded), and there is a path neighbour z = y+σe_i with i ≥ 2, σ = ±1. We have f(z) ≤ f(y)+1/4.

*The set.* Put U = {y−e₁, z−e₁} ∪ W, W = {y+aσe_i−be₁ : a ∈ {−1,0,1,2}, b ∈ {2,3,4,5}} (18 sites). Then U ⊂ B(y,5).

*Neighbours.* For x ∈ W we have f(x) ≤ f(y)+|a|/4−b ≤ f(y)−3/2, and a neighbour of x has f at most f(y)−1/2. The neighbours of y−e₁ other than y have f at most f(y)−1+1/4. The neighbours of z−e₁ other than z have f at most f(z)−1+1/4 ≤ f(y)−1/2. Also f(y−e₁) = f(y)−1 and f(z−e₁) ≤ f(y)−3/4. All sites x in U ∪ N(U), except y and z, therefore have f(x) < f(y); moreover |x'| ≤ |y'|+3 ≤ 4C−1 < t and x₁ ≥ y₁−6 ≥ t−5 ≥ −t. By (1.1) they are not in s. So U ∩ s = ∅, and y, z are the only sites of s with a neighbour in U.

*Two paths.* Write (column, row) for the sites of W, column = a+2 ∈ {1,…,4}, row = b−1 ∈ {1,…,4}. The site below y−e₁ is (2,1), the site below z−e₁ is (3,1). Two different paths from (2,1) to (3,1) through all 16 sites of W are

- (2,1)(1,1)(1,2)(1,3)(1,4)(2,4)(2,3)(2,2)(3,2)(3,3)(3,4)(4,4)(4,3)(4,2)(4,1)(3,1),
- (2,1)(1,1)(1,2)(2,2)(2,3)(1,3)(1,4)(2,4)(3,4)(4,4)(4,3)(3,3)(3,2)(4,2)(4,1)(3,1).

With y, y−e₁ in front and z−e₁, z behind they give two different paths from y to z whose other sites are exactly the sites of U. ∎

## 2. Statement 4

If k has the property, every k' ≥ k has it (a ball of radius ≥ k' has radius ≥ k, and the other conditions for k' contain those for k). Suppose that no k has it. Then for every k there are a path s_k, an open ball B_k with centre c_k and radius R_k ≥ k, and a site y_k as in the statement, with (i) and (ii). Translate so that y_k = 0. As 0 ∈ s_k is not in B_k and has distance at most 1 from it, R_k ≤ |c_k|₂ ≤ R_k+1.

**Limit.** Let E_k be the set of steps of s_k. By a diagonal choice we pass to a subsequence such that in every finite window the sets E_k are eventually constant and ν_k = −c_k/|c_k|₂ converges to a unit vector ν. Let E be the limit of the E_k and S the set of the sites of the edges in E. No end of s_k lies in B(0,k), so every site of s_k in B(0,k−1) has exactly two steps. Consequently 0 ∈ S; a site x is in S if and only if x ∈ s_k for all large k; and *every x ∈ S lies on exactly two edges of E*. Conditions (i) and (ii) pass to the limit without restriction to a window:

- (i*) if {u,v} ∈ E and e is a unit vector ±e_j orthogonal to v−u, then u+e ∈ S or v+e ∈ S;
- (ii*) if {x,z}, {z,x'} ∈ E are different and x, z, x' are not on a line, then x+x'−z ∈ S.

*S has no site x with ⟨x,ν⟩ < −1.* For such x, |x−c_k|₂² = |c_k|₂²+2|c_k|₂⟨x,ν_k⟩+|x|₂², and R_k² ≥ (|c_k|₂−1)² = |c_k|₂²−2|c_k|₂+1. As |c_k|₂ → ∞ and ⟨x,ν_k⟩+1 converges to a negative number, x ∈ B_k for large k, so x ∉ s_k.

**Lowest sites.** Let h(x) = ⟨x,ν⟩ and m = inf_S h ≥ −1. By reflections and a permutation of the coordinates we may assume ν_i ≥ 0 for all i and ν₁ = max ν_i > 0. Let A = {i : ν_i = ν₁} and let ε > 0 be the minimum of ν₁ and of the numbers ν₁−ν_i, i ∉ A.

**(2.1)** *Let x ∈ S, h(x) < m+ε. Then the two edges of E at x are {x,x+e_i} and {x,x+e_j} with i ≠ j in A, and x+e_i−e_l, x+e_j−e_l ∈ S for all l ∈ A.*

Proof. For l ∈ A we have h(x−e_l) = h(x)−ν₁ < m, so x−e_l ∉ S. Let {x,x+σe_i} ∈ E, σ = ±1. If i ∉ A, then (i*) with the step {x,x+σe_i} and e = −e₁ gives x+σe_i−e₁ ∈ S, because x−e₁ ∉ S. So h(x)+σν_i−ν₁ ≥ m > h(x)−ε, that is σν_i > ν₁−ε, which contradicts ν_i ≤ ν₁−ε. So i ∈ A, and σ = 1 because x−e_i ∉ S. The two edges are different, so i ≠ j. If l ∈ A, l ≠ i, then (i*) with the step {x,x+e_i} and e = −e_l gives x+e_i−e_l ∈ S; for l = i this site is x. The same for j. ∎

Choose z ∈ S with h(z) < m+ε and let Z = {x ∈ S : h(x) = h(z)}. (2.1) holds for all x ∈ Z; let W(x) = {x+e_i, x+e_j} be the two E-neighbours of x. The sites w−e_l with w ∈ W(x), l ∈ A have the height h(z), so they are in Z.

**(2.2)** *W(x) ∩ W(x') = ∅ for x ≠ x' in Z.* If w = x+e_i = x'+e_{i'} is in both sets, then i ≠ i', so x, w, x' are successive and not on a line, and x+x'−w = x−e_{i'} has height h(z)−ν₁ < m. This contradicts (ii*).

For a finite set F ⊂ Z let F' = {w−e_l : w ∈ W(x), x ∈ F, l ∈ A} ⊂ Z. By (2.2) there are 2|F| sites w, so 2|F||A| pairs (w,l), and every site of F' comes from at most |A| pairs. Hence |F'| ≥ 2|F|. Put F₀ = {z}, F_{j+1} = F_j'. Then |F_j| ≥ 2^j, but F_j ⊂ B(z,j) has at most (2j+1)^d sites. This is a contradiction for large j. ∎

(For |A| = 1 already (2.1) is contradictory. The staircase x₁+x₂ ∈ {0,1} in Z² shows that (ii) is needed: it has no step as in (i) on its lower side.)

## 3. Statement 3

Let ω be the given configuration and ω' the new one. Let 𝒬_a be the disjoint cubes, U = ∪U_a. The rule is consistent: a site of U_b is not in N(U_a) for a ≠ b, because N(U_a) ⊂ 𝒬_a and U_b ⊂ 𝒬_b. Let ℓ_a ≥ 1 be the largest number of sites of U_a on a path from u_a to v_a whose other sites are in U_a.

*(a) Replacing gives open fillings in ω'.* The sites of r stay open: a site of r with a neighbour in U_a is u_a or v_a, and these are not closed for a, nor for b ≠ a because 𝒬_a ∩ 𝒬_b = ∅. The sets U_a are disjoint from r and from each other. So replacing every step (u_a,v_a) by a path from u_a to v_a with other sites in U_a gives an open filling of L in ω', and with longest paths its size is |r|+Σℓ_a.

*(b) Contraction.* Let ρ be an open filling of L in ω'. The ends of its paths are sites of the pairs of L, so they are in V(r) and not in U. Consider a maximal run of successive sites in U on a path of ρ. All its sites are in one U_a (sites of different U_a are not neighbours), it is not at an end of the path, and the sites before and after it are outside U, open in ω', and have a neighbour in U_a. So they are u_a and v_a, in some order, and there is at most one such run for every a. Delete all runs. As u_a and v_a are neighbours, we get a set ρ₀ of disjoint paths in Q that join the pairs of L; its sites are outside U and open in ω', hence open in ω. So |ρ₀| ≤ |r|. The run in U_a has at most ℓ_a sites. So |ρ| ≤ |ρ₀|+Σℓ_a ≤ |r|+Σℓ_a.

*(c)* By (a) and (b) the maximal size in ω' is |r|+Σℓ_a. If ρ has this size, then |ρ₀| = |r|, so ρ₀ = r by uniqueness, and for every a there is a run in U_a with ℓ_a sites; it replaces the step (u_a,v_a) of r. ∎

## 4. Constants, cubes, and two lemmas on one cube

d ≥ 2 is fixed. Let k be the integer of Statement 4, C = 3k+1+dk, t = 4C+10, Θ₀ = (2t+1)^d. Let L₀ = 2ℓ+1 be odd with ℓ ≥ t+C+2k+10, q_w = L₀w+[−ℓ,ℓ]^d and Q_w = ∪_{|w'−w| ≤ 2} q_{w'} for w ∈ Z^d. So Q_w is a cube of side 5L₀; Q₀ = {|x| ≤ R₀} with R₀ = 2L₀+ℓ. Put

m₀ = ⌊(L₀−2k−1)/(2d(2k+1)^{2d})⌋, and choose L₀ so large that m₀ ≥ 4·5^dΘ₀.

L₀ depends only on d. For a path s in a configuration ω we call

- *flexible place*: a step {u,v} of s and a unit vector e ⊥ v−u such that u+e, v+e are open and not in s (a *bump*); or three successive sites x, z, x' of s, not on a line, such that x+x'−z is open and not in s (a *flip*);
- *surgery place*: a step {y,z} of s and a set U of 18 sites with U ∩ s = ∅ such that y, z are the only sites of s with a neighbour in U and there are at least two different paths from y to z whose other sites are exactly the sites of U.

A place *lies in* Q_w if all its sites are in Q_w and, for a surgery place, also N(U) ⊂ Q_w. A cube Q_w is *crowded* if it contains at least m₀ closed sites. T_w is the event that all sites of L₀w+[−t,t]^d are closed and all other sites of Q_w are open.

A site c ∈ Z^d is called *free* (for s) if the open ball B₂(c,k) contains no site of s.

**(4.1)** *Let c, c' be neighbours, c free, c' not free, no end of s in B(c,2k). Then there are x ∈ s with |x−c| ≤ k and a bump or a flip position with all sites in B(x,k) ⊂ B(c,2k) and with u+e, v+e ∉ s, respectively x+x'−z ∉ s.* Indeed there is x ∈ s with |x−c'|₂ < k, so |x−c|₂ < k+1. The ball B₂(c,k) has no site of s and its distance to x is less than 1. Statement 4 says that (i) or (ii) fails. If moreover all sites of B(x,k) are open, this is a flexible place.

**Lemma 4.1.** *Let q_w ∩ s = ∅, let s visit a cube q_{w'} with |w'−w|₁ = 1, and let no end of s be in Q_w. If Q_w is not crowded, then s has a flexible place in Q_w.*

Proof. Let w = 0 and r = R₀−2k−1, G = {c ∈ Z^d : |c| < r}. The sites c with |c| ≤ ℓ−k are free. Let 𝒪 be the set of the sites of G that can be joined to 0 by a nearest-neighbour path of free sites in G, and ∂𝒪 the set of the sites of G∖𝒪 with a neighbour in 𝒪. The sites of ∂𝒪 are not free. For each c' ∈ ∂𝒪 take a neighbour c ∈ 𝒪 and x = x(c') as in (4.1); note |x−c'| < k and B(x,k) ⊂ B(c,2k) ⊂ Q₀. Every x is obtained from at most (2k+1)^d sites c'. If one of the cubes B(x,k) has only open sites, we are done. Otherwise each of them contains a closed site, and a closed site is in at most (2k+1)^d of them; so Q₀ has at least |∂𝒪|/(2k+1)^{2d} closed sites. It remains to show |∂𝒪| ≥ (L₀−2k−1)/(2d).

The path s has a site x₀ with |x₀| ≤ L₀+ℓ and leaves Q₀; |·| changes by at most 1 in every step. So for each of the L₀−2k−1 integers j ∈ [L₀+ℓ, r−1] there is x^{(j)} ∈ s with |x^{(j)}| = j. By the pigeonhole principle there are a coordinate direction, say +e₁, and a set 𝒥 of at least (L₀−2k−1)/(2d) of these j with x^{(j)}₁ = j. Let Π_j = {c ∈ G : c₁ = j}; it is connected and contains x^{(j)}, which is not free, so not in 𝒪. If Π_j ∩ 𝒪 ≠ ∅ for all j ∈ 𝒥, every Π_j contains a site of ∂𝒪, and |∂𝒪| ≥ |𝒥|. If Π_j ∩ 𝒪 = ∅ for some j ∈ 𝒥, then for every c = (0,c'') with |c''| ≤ ℓ−k the segment from c ∈ 𝒪 to (j,c'') ∉ 𝒪 contains a site of ∂𝒪; these segments are disjoint, so |∂𝒪| ≥ 2(ℓ−k)+1 = L₀−2k. ∎

**Lemma 4.2.** *Let T_w occur, let s be open, let s visit q_w, and let no end of s be in Q_w. Then s has a flexible place or a surgery place in Q_w.*

Proof. Let w = 0, D = [−t,t]^d, r as before, G₁ = {c ∈ Z^d : t+2k+1 ≤ |c| < r}. G₁ is connected (d ≥ 2). For c ∈ G₁ all sites of B(c,2k) are in Q₀∖D, so they are open. Suppose that there is no flexible place in Q₀. The path s goes from a site x₀ with |x₀| ≤ ℓ to the outside of Q₀, so it has a site x₁ in G₁, and x₁ is not free. If G₁ contained a free site, a path in G₁ from it to x₁ would contain neighbours c, c' as in (4.1), and we would have a flexible place. So no site of G₁ is free. For c = (t+2k+1)e₁ ∈ G₁ this gives y₀ ∈ s with |y₀−c|₂ < k. So (y₀)₁ > t+k+1, |y₀'| < k ≤ t and f(y₀) < t+3k+1+(d−1)k/4 ≤ t+C. The sites of D are closed, so s has no site there, and s has no end in Q₀. Statement 5 (proof in Section 1: |U| = 18) gives a surgery place; all its sites and N(U) are in {|x| ≤ t+C+7} ⊂ Q₀. ∎

## 5. Every long path from 0 has many places

**Lemma 5.1.** *There is q₀ = q₀(d) > 0 such that for every q ∈ (0,q₀] there are c₃, c₂ > 0 and n₁ with the following property. For n ≥ n₁, with probability at least 1−e^{−c₂n}, for every open path s from 0 with at least n sites there are at least c₃n sites w in one residue class of Z^d modulo 5 such that s has a flexible place or a surgery place in Q_w.* (For w in one class the cubes Q_w are disjoint.)

Proof. For s let 𝒱 = {w : q_w ∩ s ≠ ∅}. This is a finite connected set that contains 0 and has at least n/L₀^d elements. Let ∂𝒱 be the set of the w ∉ 𝒱 with a neighbour in 𝒱, v = |𝒱|, b = |∂𝒱|. We show that outside an event of probability at most e^{−c₂n}, *for every* finite connected 𝒱 ∋ 0 with v ≥ v₀ := n/L₀^d:

(5.1) at least c₁v of the sites w are useful, where w is useful if w ∈ 𝒱 and T_w occurs, or w ∈ ∂𝒱 and Q_w is not crowded.

The lemma follows: at most 2·5^d cubes Q_w contain an end of s; for the other useful w Lemma 4.2 or Lemma 4.1 applies; take the residue class with the most useful w.

*Number of sets.* The number a_{v,b} of connected sets 𝒱 ∋ 0 with these parameters satisfies a_{v,b}λ^v(1−λ)^b ≤ 1 for all λ ∈ (0,1) (the events that 𝒱 is the open cluster of 0 are disjoint). With λ = v/(v+b): log a_{v,b} ≤ v log(1+b/v)+b log(1+v/b) ≤ b(1+log(1+v/b)).

*Probabilities.* P(T_w) = ρ := q^{Θ₀}(1−q)^{(5L₀)^d−Θ₀} and P(Q_w crowded) ≤ α := ((5L₀)^dq)^{m₀}. For w in one residue class modulo 5 these events are independent. Put ζ = q^{3Θ₀/2}. All statements "q small" below depend only on d.

*Case b ≥ ζv.* If fewer than b/2 of the w ∈ ∂𝒱 are useful, then at least b/2 of the cubes Q_w, w ∈ ∂𝒱, are crowded, at least b/(2·5^d) of them in one residue class. For fixed 𝒱 the probability is at most 5^d2^bα^{b/(2·5^d)}. As m₀/(2·5^d) ≥ 2Θ₀, the expected number of such 𝒱 with given v, b is at most

5^d exp(b[1+log(1+1/ζ)+log 2−2Θ₀ log(1/q)+2Θ₀ log((5L₀)^d)]) ≤ 5^d exp(b[C(d)−½Θ₀ log(1/q)]) ≤ 5^de^{−b}

for q small. (We need (5L₀)^dq < 1.) The sum over b ≥ ζv and v ≥ v₀ is at most C(q,d)e^{−ζv₀}. Outside this event at least b/2 ≥ ζv/2 sites are useful.

*Case b < ζv.* The number of such 𝒱 with given v is at most (ζv+1)exp(ζv(1+log(1+1/ζ))), because b(1+log(1+v/b)) increases with b. One residue class contains N ≥ v/5^d sites of 𝒱, and P(T_w occurs for less than ρN/2 of them) ≤ e^{−ρN/8}. For q small, ρ ≥ q^{Θ₀}/2 and ζ(1+log(1+1/ζ)) ≤ q^{5Θ₀/4} ≤ ρ/(16·5^d). So the expected number of the 𝒱 with less than ρv/(2·5^d) useful sites is at most (ζv+1)e^{−ρv/(16·5^d)}; the sum over v ≥ v₀ is exponentially small in n.

So (5.1) holds with c₁ = min(ζ/2, ρ/(2·5^d)). ∎

*Remark.* This is the only place where q must be small: the probability of a crowded cube, about q^{m₀}, must be much smaller than the probability ρ, about q^{Θ₀}, of the event T_w. It is possible because m₀ grows with L₀ and Θ₀ does not depend on L₀.

## 6. The surgery and the contraction

Let s be an open path from 0 in ω, and let 𝒜 be a set of surgery places a = (y_a,z_a,U_a) of s in disjoint cubes Q_{w_a} =: Q_a. For J ⊂ 𝒜 let ω^J be the configuration in which, for every a ∈ J, all sites of U_a are open and all sites of N(U_a)∖{y_a,z_a} are closed, and which agrees with ω elsewhere. Let s^J be s with every step {y_a,z_a}, a ∈ J, replaced by the first path (in a fixed order) from y_a to z_a whose other sites are exactly the sites of U_a. As in Section 3(a), s^J is an open path from 0 in ω^J, and |s^J| = |s|+18|J|.

**Lemma 6.1.** *Let π' be an open path from 0 in ω^J, and let π be obtained from π' by deleting all sites in ∪_{a∈J}U_a. Then π is an open path from 0 in ω, |π'| ≤ |π|+18|J|, initial segments of π' are contracted to initial segments of π, and for given π and J there are at most C₁^{|J|} possible π', where C₁ depends on nothing.*

Proof. 0 ∈ s, so 0 ∉ U_a. Let R be a maximal run of successive sites of π' in ∪U_a; it lies in one U_a. Its predecessor exists, is outside ∪U_b, is open in ω^J and has a neighbour in U_a; so it is y_a or z_a. If π' does not end with R, the successor is also y_a or z_a, and it is different from the predecessor. As y_a and z_a are neighbours, deleting R leaves a path. The remaining sites are outside ∪U_a and open in ω^J, hence open in ω. For every a at most two runs are in U_a (one after y_a, one after z_a), with at most 18 sites together. π' is determined by π and, for every a ∈ J, by the two (possibly empty) sequences of different sites of U_a that follow y_a and z_a. The statement on initial segments is clear. ∎

## 7. Proof of Statement 1

Let q ∈ (0,q₀], and c₂, c₃ as in Lemma 5.1. All paths below have at most 4n sites and all changes are made in cubes Q_w close to them, so for large n we may work with configurations ω in the finite box B(0,5n) (sites outside count as closed). 𝒢 is the event that the conclusion of Lemma 5.1 holds for all open paths from 0 that have at least n and at most 2n sites; P(𝒢^c) ≤ e^{−c₂n}. ω^J and ω differ in at most |J|(5L₀)^d sites, so P(ω) ≤ γ^{|J|}P(ω^J) with γ = min(p,q)^{−(5L₀)^d}. C₄, C₅,… depend only on d.

*Loops.* Let σ be a path. An index i is a *loop* of σ if there is a second path from σ_i to σ_{i+19} whose other sites are exactly σ_{i+1},…,σ_{i+18}. If i₁ < … < i_f are loops with i_{g+1} ≥ i_g+19, we can replace any subset of these 18-tuples by the second paths. This gives 2^f different paths with the same set of sites, the same length, the same first site and the same last site as σ.

Let M(ω) ≤ ∞ be the largest number of sites of an open path from 0. Constants are chosen in the order ε, η, ε₂, δ, each small enough in terms of the previous ones and of q, d. Let N₁ = ⌈(1+η)n⌉.

### 7.1. Case n ≤ M(ω) < N₁

Let 𝒢₁ be the set of the ω ∈ 𝒢 with n ≤ M(ω) < N₁ and N_n(ω) ≤ 2^{δn}. For ω ∈ 𝒢₁ let 𝓛(ω) be the set of the open paths from 0 with M(ω) sites. Its elements have at most N_n(ω) initial segments with n sites, so |𝓛(ω)| ≤ 2^{δn}(2d)^{ηn}. Let s be the first element of 𝓛(ω).

*Few flexible places.* s has no bump, since a bump would give an open path from 0 with M(ω)+2 sites. Flips in disjoint cubes can be made independently and give elements of 𝓛(ω). So at most log₂|𝓛(ω)| < c₃n/2 of the disjoint cubes of Lemma 5.1 contain a flexible place. So s has surgery places in at least c₃n/2 disjoint cubes Q_w, w in one residue class. Let 𝒜(ω) be the set of these places, one for every cube, chosen by a fixed rule.

*Longest paths after the surgery.* Let J ⊂ 𝒜(ω), |J| = j := ⌈εn⌉. By Lemma 6.1 every open path from 0 in ω^J has at most M(ω)+18j sites. s^J has this number of sites. So M(ω^J) = M(ω)+18j, and the elements of 𝓛(ω^J) are contracted to elements of 𝓛(ω). Hence s^J ∈ 𝓛(ω^J) and |𝓛(ω^J)| ≤ C₁^j2^{δn}(2d)^{ηn} ≤ C₄^j, if δ, η ≤ ε.

*Multiplicity.* Let ω' be given. We bound the number of the pairs (ω,J) with ω ∈ 𝒢₁ and ω^J = ω'. If there is one, then |𝓛(ω')| ≤ C₄^j. There are at most C₄^j possibilities for σ = s^J. Every a ∈ J gives a loop i_a of σ, because s^J passes through y_a, the 18 sites of U_a and z_a, or in the opposite order. By the remark on loops (the changed paths are in 𝓛(ω') too), σ has at most log₂|𝓛(ω')| loops with mutual distances ≥ 19, so at most 19 log₂|𝓛(ω')| ≤ C₅j loops: take the smallest loop, delete the at most 19 loops at distance less than 19 from it, and repeat. So there are at most 2^{C₅j} possibilities for the set {i_a : a ∈ J}. It determines, together with the residue class (5^d possibilities), the cubes Q_a, a ∈ J. Outside these cubes ω = ω'; inside there are at most 2^{(5L₀)^dj} possibilities. Finally ω and the cubes determine J ⊂ 𝒜(ω). So the multiplicity is at most C₆^j.

*Conclusion.* With m = ⌈c₃n/2⌉:

binom(m,j) P(𝒢₁) ≤ Σ_{ω∈𝒢₁} Σ_J P(ω) ≤ γ^j Σ_ω Σ_J P(ω^J) ≤ (γC₆)^j.

As binom(m,j) ≥ (m/j)^j ≥ (c₃/(4ε))^j for n ≥ 1/ε, we get P(𝒢₁) ≤ (4εγC₆/c₃)^j ≤ 2^{−εn} if ε ≤ c₃/(8γC₆).

### 7.2. Case M(ω) ≥ N₁

Now ε and η ≤ min(ε, c₃/8) are fixed. Let κ = c₃/8, and let 𝒢₂ be the set of the ω ∈ 𝒢 with M(ω) ≥ N₁ and N_n(ω) ≤ 2^{δn}. For ω ∈ 𝒢₂ let s be the first open path from 0 with exactly N₁ sites. By Lemma 5.1 it has places in at least c₃n disjoint cubes. The *index* of a place is the smallest index i such that s_i is one of its sites on s. Different cubes give different indices, so at most (η+κ)n+2 ≤ c₃n/3 places have index > (1−κ)n. We keep the others, at least 2c₃n/3.

*Few flexible places.* Suppose that at least c₃n/3 of them are flexible. Take f = ⌊κn/3⌋ of these (κ < c₃). For every subset A of them, do the bumps and flips of A. This gives an open path s_A from 0 with at least N₁ ≥ n sites. If A ≠ A', let i be the smallest index of a place in the symmetric difference. Up to the site s_i the paths s_A and s_{A'} agree, and the next sites are different; this happens at a position ≤ (1−κ)n+2f+1 ≤ n. So the initial segments with n sites are different, and N_n(ω) ≥ 2^f > 2^{δn}, a contradiction. So s has surgery places of index ≤ (1−κ)n in at least c₃n/3 disjoint cubes; 𝒜(ω) is defined with these.

*Surgery.* Let j = ⌈ε₂n⌉ with 18j ≤ ηn/2 and 18j+19 ≤ κn, and J ⊂ 𝒜(ω), |J| = j. For a configuration ω' let 𝓔(ω') be the set of the open paths from 0 with n sites in ω' that are initial segments of open paths with at least N₁ sites. Let σ be the initial segment of s^J with n sites. Then σ ∈ 𝓔(ω^J), and σ contains the loops of all a ∈ J completely, because 18j+19 ≤ κn.

Let ρ' ∈ 𝓔(ω^J), extended to π' with N₁ sites. By Lemma 6.1, π' is contracted to an open path π in ω with at least N₁−18j ≥ n sites, and ρ' to an initial segment ρ of π with i sites, n−18j ≤ i ≤ n. So ρ is an initial segment of an open path from 0 with n sites. For every i there are at most N_n(ω) ≤ 2^{δn} such ρ. Hence |𝓔(ω^J)| ≤ (18j+1)2^{δn}C₁^j ≤ C₇^j, if δ ≤ ε₂.

*Multiplicity.* Given ω' = ω^J there are at most C₇^j possibilities for σ ∈ 𝓔(ω'). If the loops of σ are used to change σ, the set of sites and the last site stay the same, so the extension to N₁ sites is still possible, and the new paths are in 𝓔(ω'). So σ has at most 19 log₂|𝓔(ω')| ≤ C₈j loops, and as in 7.1 the multiplicity is at most C₉^j. With m = ⌈c₃n/3⌉ we get P(𝒢₂) ≤ (γC₉)^j/binom(m,j) ≤ (6ε₂γC₉/c₃)^j ≤ 2^{−ε₂n} for ε₂ ≤ c₃/(12γC₉).

### 7.3. End

{1 ≤ N_n ≤ 2^{δn}} ⊂ 𝒢^c ∪ 𝒢₁ ∪ 𝒢₂, so its probability is at most e^{−c₂n}+2^{−εn}+2^{−ε₂n} ≤ e^{−δn} for δ small and n large. ∎

## 8. Proof of Statement 2

If w₀ is constant, N^max_n is the number of all paths, at least d^{n−1}. Otherwise replace w by an increasing affine function of w; the maximising paths stay the same because all paths have n sites. So let min w = 0, max w = 1, and let all other values be at most 1−g, g > 0. A site is open if w = 1; q = P(w₀ < 1) ∈ (0,q₀], where q₀ is that of Statement 1, reduced so that 1−q₀ is larger than the critical value for site percolation on Z^d and q₀ ≤ 1/2. Let θ > 0 be the probability that 0 is in an infinite open cluster.

**(8.1)** *Let τ_n be the smallest number of closed sites on a path with n sites from 0. Then P(τ_n ≥ m) ≤ (1−θ)^m.* (This is part (a) of S14' in its stronger form.) Let Λ = {|x|₁ ≤ n} and D(x) the smallest number of closed sites on a path in Λ from 0 to x, both ends included. A path from 0 to {|x|₁ = n} has at least n sites, so D ≥ τ_n ≥ m on this sphere. Along any path from 0 in Λ, D increases by at most 1, and only at closed sites. So for i = 1,…,m the set of the closed sites x with D(x) = i meets every path from 0 to the sphere. These m sets are disjoint. So the decreasing event "0 is not joined to the sphere by an open path" occurs m times disjointly, and the van den Berg–Kesten inequality gives the claim.

Let δ₁ be the δ of Statement 1 and let δ₂ > 0. Suppose τ_n ≤ δ₂n and N^max_n ≤ 2^{δn}, δ ≤ δ₁. Let s be the first maximising path, W its weight and D_s the set of its closed sites. A path with τ_n closed sites has weight at least n−τ_n, so g|D_s| ≤ n−W ≤ τ_n and |D_s| ≤ δ₂n/g. Let w̃ be w with the values on D_s replaced by 1. If π is a path from 0 with n sites that is open for w̃, then its closed sites for w are in D_s, so w(π) = n−Σ_{x∈π∩D_s}(1−w_x) ≥ n−Σ_{x∈D_s}(1−w_x) = W. So π is a maximising path for w. Hence 1 ≤ N_n(w̃) ≤ N^max_n(w) ≤ 2^{δn}.

*Multiplicity of w ↦ w̃.* Given w̃, s is one of the at most 2^{δn} open paths, D_s is a subset of s with at most δ₂n/g sites, and there are at most |supp|^{|D_s|} values on it. Moreover P(w) ≤ P(w̃)·P(w₀=1)^{−|D_s|} ≤ 2^{|D_s|}P(w̃) (in a finite box). So

P(τ_n ≤ δ₂n, N^max_n ≤ 2^{δn}) ≤ 2^{δn}·e^{H(δ₂/g)n}(2|supp|)^{δ₂n/g}·P(1 ≤ N_n ≤ 2^{δ₁n}), H(u) → 0 as u → 0.

The last factor is at most e^{−δ₁n}. Choose δ₂ so small that the middle factors are at most e^{δ₁n/4}, and δ ≤ δ₁/4. With (8.1) for m = ⌈δ₂n⌉ this gives P(N^max_n ≤ 2^{δn}) ≤ (1−θ)^{δ₂n}+e^{−δ₁n/2} ≤ e^{−δn} for smaller δ and n large. ∎

*The same with S14' as a black box.* In S14' the paths have n steps, that is n+1 sites, and M_n = n+1 means that there is an open path with n+1 sites; then the maximal paths are exactly the open ones. So (Sat) of S14' is Statement 1 with n+1 in place of n. It holds for q ≤ q₀, and S14' then gives Statement 2, because the top value percolates.

## 9. Checks

*Numerical checks* (scripts outside the repository, in `/tmp/blindA2_saw4/`).

- Statement 3: 400 random configurations in a 5×4 box with one to three pairs and a unique maximal filling, random sets U with at most 4 sites; all fillings before and after the surgery were listed. The maximal fillings were exactly the predicted ones in all cases.
- Lemma 6.1 and the first two steps of 7.1: 250 random surgeries in a 5×5 box, sets U with at most 6 sites; the longest path from 0 gained exactly |U| sites, and every new longest path was contracted to an old one. (Another old longest path may use a site that has been closed. Only the inclusion is used above.)
- Statement 4: for the limit object of Section 2 in the window [−W,W]^d a SAT solver finds no edge set with (i*), (ii*) and 0 ∈ S: W = 1 suffices for ν parallel to (1,0), (2,1), (3,2), (1,0,0), (2,1,1), and W = 2 for (1,1), (1,1,0), (1,1,1), (2,2,1); for the last four there are solutions with W = 1.
- Statement 5: the set U and the two paths of Section 1 were constructed for 150 random paths in each of five cases, (d,C) = (2,1), (2,3), (3,1), (3,2), (4,1); all assertions held.
- Lemma 4.1: the lower bound for |∂𝒪| was checked for 119 random planar paths (k = 1, 2, 3).

*Special cases.* d = 2 is included everywhere (one lateral direction in Statement 5 is enough; the annulus G₁ is connected). In Statement 5 the case y' = 0 is allowed; then both lateral neighbours have the same f. In Statement 3, one-site paths (x = y) and several pairs do not disturb the argument. Statement 1 is not empty: P(N_n ≥ 1) stays above the percolation probability, and P(0 is in a finite open cluster with a path of n sites) is not exponentially small, so the bound is not only a statement on finite clusters.

*Size of δ.* All constants in Sections 5–7 are powers of q up to factors that depend on d. So the proof gives δ = q^{C(d)}. For every fixed q this is positive, and it tends to 0 with q.

*Where small q is used.* Only in Lemma 5.1, in the case of many unvisited cubes next to visited ones. An unvisited cube with many closed sites around it does not help, because Statement 4 may give a place whose free sites are closed. The surgery is not available there in general: if the visited region ends in a "staircase", so that every site outside s next to s has two or more neighbours in s, no set U as in Statement 5 exists. (Z^d is bipartite, so no site is a neighbour of both y and z.)

## 10. Literature (searched after the proofs were written, 13:52–14:00 PT)

- H. Duminil-Copin, H. Kesten, F. Nazarov, Y. Peres, V. Sidoravicius, *On the number of maximal paths in directed last-passage percolation*, Ann. Probab. 48 (2020), arXiv:1801.05777, Theorem 1: the statement for directed paths and all finitely valued weights. On paths that are only self-avoiding they write: "It also seems very likely that the theorem can be generalized to the non-directed case", which "would require a certain amount of work".
- S. Nakajima, J. Stat. Phys. 174 (2019), arXiv:1709.03647, Theorem 1: exponentially many optimal paths between two points in first-passage percolation (non-directed, no prescribed number of sites). A. Jacquet, arXiv:2204.02021 and 2310.04091 (titles only): geodesics cross every pattern.
- R. Fukushima, S. Junk, arXiv:2103.13687 (title only): number of open paths in oriented percolation. H. Lacoin, arXiv:1203.6051: number of open self-avoiding paths on the supercritical cluster (upper growth rate).

I found no statement on the number of maximal self-avoiding paths with a prescribed number of sites, and none on the event 1 ≤ N_n ≤ 2^{δn}. Verdict: Statements 1 and 2 are new as far as I can tell. The method (local surgery, a multi-valued map, counting preimages) is standard; Lemma 5.1, the exactness of the surgery for longest paths and Statement 4 are the new parts. The search was short: two arXiv and citation queries and four web queries. No text from an older public copy of this repository appeared.
