Curated by Paata Ivanisvili

# Blind reconstruction of `blind_statements_A.md` (N210, critical value and a neighbourhood above it, every dimension)

**Level 1.** Final version, 22 December 2026, 15:40 PT (start 14:56 PT, first version with complete proofs 15:24 PT). The hints were not opened.

*What was read.* The rules, `blind_statements_A.md` (md5 9c979db1…), `targets/saw-maximal-paths-2/constructor_A_part5.md`, and in the sheet N210 the statements of Theorems 1–5 and the beginnings of some other lines, found by a word search ("critical", "room", "percolat"). The papers in Section 10 were looked up after 15:24 PT. Against the rules I ran one `git log` command at 15:39 PT, after the proofs and checks were finished; it was restricted to this report file and showed only the short hash and the date of its last commit.

## Verdicts

| Statement | Verdict | Where |
|---|---|---|
| 1 (exponential decay for open paths without good edges, p ≤ p_c+κ) | **VALID**, full proof | Sections 1–7 |
| 2 (the conjecture of N210 for p_c ≤ P(max) ≤ p_c+κ) | **VALID**, full proof from Statement 1 and the verified Claim M | Section 8 |

No hypothesis had to be changed. In Statement 1 the constant c can be chosen depending only on d, for all p ≤ p_c+κ.

**Route.** The theorem on enhancements is not used as a black box; its scheme is carried out with an explicit local modification. A site is *weak* if a path without good edges cannot pass through it for a local reason. Delete weak sites independently with probability s. This gives a model with parameters (p,s) in which 0 ↔ ∂B_n is increasing in p and decreasing in s. If a site x is pivotal, the configuration near x can be changed so that the deletion of one weak site is pivotal (Lemma 2.1). This gives ∂_pθ_n ≤ −M ∂_sθ_n with a constant M = M(d), and lets us move from (p_c−κ, 1/4) to (p_c+κ, 3/4) without increasing θ_n. The corner problem (both arms of the path reach the box at the same corner, so that they cannot be led into the box separately) is solved by taking N[cube] in place of a cube: then the short path that joins the two arms at a corner has a good edge itself, whose room lies in N[cube] (Section 5, cases 1 and c3).

**Notation.** |·| maximum norm, |·|₁ sum norm, B(x,r) = {|y−x| ≤ r}, y ~ y' means |y−y'|₁ = 1. "Configuration" ω: set of open sites. ω^x, ω_x: ω with x opened, closed. 0 < p_c < 1 is known.

---

## 1. Good edges and weak sites

Let u ~ v, e = v−u, f ⊥ e a unit vector. A site y = u+ae+kf+w, w orthogonal to e and f, has *level* k (with respect to u, f). The sites of U_{f,c}(u,v) have levels 1,…,6, and the only ones of level 1 are u+f and v+f. Hence

**(1.1)** *the only sites of N[U_{f,c}(u,v)] of level ≤ 0 are u and v;* and for c = −2 the numbers a are in {−2,…,1} on U and in {−3,…,2} on N[U].

Also N[U_{f,c}(u,v)] ⊂ B(u,7), and U_{f,c}(v,u) = U_{f,−2−c}(u,v). So "good" is a property of the edge {u,v} that depends only on the configuration in B(u,7).

**Definition.** An open site z is *weak* if it has at most one open neighbour, or if it has exactly two open neighbours and at least one of the edges from z to them is good. This depends only on the configuration in B(z,7).

**(1.2)** *If ω ⊂ ω' and z is open and not weak in ω, then z is not weak in ω'.* If z has three open neighbours in ω, this is clear. Otherwise z has exactly two, v and w, and {z,v}, {z,w} are not good in ω. If z has a third open neighbour in ω', it is not weak. If not, then every set N[U_{f,c}(z,v)] contains an open site of ω different from z, v, so {z,v} is not good in ω'; the same for w.

**(1.3)** *If γ is an open path without good edges, no site of γ except possibly its ends is weak.* A site z of γ that is not an end has two open neighbours on γ. If it were weak, these would be its only open neighbours, and one of the two steps of γ at z would be good.

## 2. The model with two parameters

Fix n. Let ω be a configuration on B_{n+7} and Y ∈ {0,1}^{B_{n−1}∖{0}} (*marks*). Under P_{p,s} all sites are open with probability p, all marks are 1 with probability s, independently. Let V(ω,Y) be the set of the open sites of B_n without the sites z ∈ B_{n−1}∖{0} that are weak and have Y_z = 1. (So 0 and the sites of ∂B_n are never deleted.) Let A_n be the event that V(ω,Y) contains a path from 0 to ∂B_n, and θ_n(p,s) = P_{p,s}(A_n). By (1.2), V(ω,Y) increases with ω and decreases with Y. By (1.3), for all p and s,

**(2.1)** P_p(0 is joined to ∂B_n by an open path without good edges) ≤ θ_n(p,s) ≤ θ_n(p,0) = P_p(0 ↔ ∂B_n)

(cut the path at its first site in ∂B_n). A site x ∈ B_{n+7} is *pivotal* for (ω,Y) if A_n occurs for (ω^x,Y) and not for (ω_x,Y). A site z ∈ B_{n−1}∖{0} is *mark-pivotal* if A_n occurs when Y_z is set to 0 and does not occur when Y_z is set to 1.

**Lemma 2.1.** *There are D and n₀, depending only on d, such that for n ≥ n₀: if x is pivotal for (ω,Y), then there is (ω',Y') that differs from (ω,Y) only at sites and marks in B(x,D), and for which some z ∈ B(x,D) is mark-pivotal.*

## 3. Statement 1 follows from Lemma 2.1

Let n ≥ n₀, N = |B(0,D)|. For given x choose (ω',Y') as a function Φ_x(ω,Y). Every value of Φ_x is taken at most 2^{2N} times, and P(ω,Y) ≤ (min(p,1−p) min(s,1−s))^{−N} P(ω',Y'). So P(x pivotal) ≤ C(p,s) Σ_{z∈B(x,D)} P(z mark-pivotal), where C(p,s) = 4^N(min(p,1−p) min(s,1−s))^{−N}. By Russo's formula for the increasing (in ω) and decreasing (in Y) event A_n, which depends on finitely many variables,

∂_pθ_n = Σ_x P(x pivotal) ≤ N C(p,s) Σ_z P(z mark-pivotal) = −N C(p,s) ∂_sθ_n.

Let M be the maximum of N·C(p,s) for p_c/2 ≤ p ≤ (1+p_c)/2, 1/4 ≤ s ≤ 3/4; it depends only on d. Put κ = min(1/(4M), p_c/2, (1−p_c)/4). For h(t) = θ_n(p_c−κ+4κ(t−1/4), t), 1/4 ≤ t ≤ 3/4, we get h' = 4κ∂_pθ_n+∂_sθ_n ≤ (4κM−1)|∂_sθ_n| ≤ 0. With (2.1), for p ≤ p_c+κ,

P_p(0 joined to ∂B_n by an open path without good edges) ≤ θ_n(p_c+κ, 3/4) ≤ θ_n(p_c−κ, 1/4) ≤ P_{p_c−κ}(0 ↔ ∂B_n) ≤ e^{−c'n}, c' > 0,

by the exponential decay below p_c. (θ_n increases with p.) For n < n₀ the probability is at most P(0 is open) ≤ p_c+κ < 1. So Statement 1 holds with a c > 0 that depends only on d. ∎

## 4. Changing a configuration near x

Let x be pivotal for (ω,Y), V^x = V(ω^x,Y), V_x = V(ω_x,Y). Then V_x ⊂ V^x and V^x∖V_x ⊂ B(x,7). Let γ = (γ_0 = 0,…,γ_m) be a shortest path in V^x from 0 to ∂B_n. Then

**(4.1)** γ_i ~ γ_j only if |i−j| = 1; γ_m is the only site of γ in ∂B_n; γ contains a site of B(x,7) (otherwise γ ⊂ V_x).

**Lemma 4.1.** *Let S be a set of sites with B(x,7)∩B_n ⊂ S ⊂ B(x₀,r), L = r+8, |x−x₀| ≤ L, Γ ⊂ V^x∖S, π ⊂ S∩B_n. Let ω' = ω outside B(x₀,L), and let the open sites of ω' in B(x₀,L) be exactly those of π and Γ∩B(x₀,L). Let Y'_z = 0 for all z ∈ (V_x ∪ Γ ∪ π)∩B(x₀,L+7), and Y'_z = Y_z for all other z. Then V' = V(ω',Y') satisfies*

Γ ∪ π ⊂ V' and V'∖π ⊂ V_x.

*In particular there is no path from 0 to ∂B_n in V'∖π.*

Proof. Γ ⊂ V_x, because V^x∖V_x ⊂ B(x,7)∩B_n ⊂ S. The sites of Γ∪π are open in ω'. Those in B(x₀,L+7) have mark 0, so they are in V'. For z ∉ B(x₀,L+7) we have ω' = ω = ω_x on B(z,7) and Y'_z = Y_z, so z ∈ V' if and only if z ∈ V_x. This proves the first inclusion, and the second one outside B(x₀,L+7). A site of V'∖π in B(x₀,L) is open in ω', so it is in Γ ⊂ V_x. Finally let z ∈ B(x₀,L+7)∖B(x₀,L), z ∉ V_x, z ∈ B_n. If z is closed in ω_x, it is closed in ω'. Otherwise z ∈ B_{n−1}∖{0}, z is weak in ω_x and Y_z = 1; also Y'_z = Y_z, because z ∉ V_x ∪ Γ ∪ π. The sites that are open in ω' and not in ω_x are in π ⊂ B(x₀,r), at distance > 7 from z. So ω' ⊂ ω_x on B(z,7), and z is weak in ω' by (1.2). So z ∉ V'. ∎

We use the lemma in this way: *if z ∈ π, z ∈ B_{n−1}∖{0}, is weak in ω', if V' contains a path from 0 to ∂B_n and V'∖{z} does not, then z is mark-pivotal for (ω',Y').* Indeed, with Y'_z = 1 the set V' becomes V'∖{z}.

## 5. Lemma 2.1 in the bulk: 21 ≤ |x| ≤ n−21

Put r = 20. In this section y_1,…,y_d are the coordinates of y−x. Let

Int = B(x,r−1), S₀ = N[Int] = Int ∪ F, F = {y : one coordinate is ±r, the others have absolute value ≤ r−1}.

F consists of 2d *faces*, {y_i = r}∩F and {y_i = −r}∩F. We have 0 ∉ S₀ and S₀ ⊂ B_{n−1}.

**(5.1)** *A site of N(S₀) has no neighbour in Int. It either has a coordinate ±(r+1) and all others of absolute value ≤ r−1, and then exactly one neighbour in S₀; or exactly two coordinates ±r and all others of absolute value ≤ r−1, and then exactly two neighbours in S₀, in two different faces.* So it has at most one neighbour in each face.

By (4.1), γ visits Int. Let a be the first and b the last site of γ in N[S₀]. As the ends of γ are not in S₀, a and b are in N(S₀). γ visits Int between a and b, so by (4.1) a ≠ b and a ≁ b. Let Γ consist of the part of γ from 0 to a (Γ₁) and the part from b to γ_m (Γ₂). Then Γ∩N[S₀] = {a,b} and Γ ⊂ V^x∖S₀. We shall choose π = (π_1,…,π_l) ⊂ S₀ such that

**(5.2)** the only pairs of neighbours in {a,b} ∪ π are the successive ones in (a,π_1,…,π_l,b);
**(5.3)** some step {u,v} of (a,π_1,…,π_l,b) with u ∈ π is a good edge in ω', that is, some N[U_{f,c}(u,v)] contains no site of Γ∪π except u, v. (N[U_{f,c}(u,v)] ⊂ B(x,L) will be clear.)

*This is enough.* Use Lemma 4.1 with S = S₀, x₀ = x. In ω' the site u has exactly two open neighbours, namely its neighbours in (a,π,b), because the open neighbours of sites of π are in N[S₀], hence in π ∪ {a,b}. By (5.3) u is weak. V' contains the path Γ₁, π, Γ₂. A path without repetitions in V'∖{u} from 0 to ∂B_n must visit π∖{u} by Lemma 4.1. By (5.2), π∖{u} consists of two parts without edges between them, one joined to V'∖π only by an edge to a, the other only by an edge to b. The path starts and ends outside π, so it would have to enter and leave such a part through the same site a or b. This is impossible. So u is mark-pivotal.

*Case 1: some u ∈ F is a neighbour of both a and b.* Put π = (u). (5.2) holds. Let i be the coordinate with |u_i| = r; by reflection u_i = r. By (5.1) each of a, b is u+e_i or u±e_m with m ≠ i and the m-th coordinate ±r. As a ≠ b, one of them is of the second kind; by symmetry (exchange a, b; reflect; permute) let a = u+e_m, u_m = r−1. Take the edge {u,a}, e = e_m, f = −e_i, c = −2. The sites of U are u+k₁e_m−ke_i with k₁ ∈ {−2,…,1}, 1 ≤ k ≤ 6. They are in Int for k₁ ≤ 0 and in F for k₁ = 1. So U ⊂ S₀ and N[U] ⊂ N[S₀]; there the only open sites of ω' are a, b, u. The level of a site y is r−y_i. As b is u+e_i or u±e_{m'} with m' ≠ i, its level is −1 or 0, and b ∉ {u,a}. By (1.1) b ∉ N[U]. So {u,a} is good and (5.3) holds.

*Case 2: no site of F is a neighbour of both a and b.* By (5.1) there are a' ∈ F, a' ~ a, and b' ∈ F, b' ~ b. Then a' ≠ b', a' ≁ b, b' ≁ a. In all subcases π starts with a' and ends with b', and *no other site of π is a neighbour of a or b*: this is clear for sites in Int, and in case 2a it follows from (5.1), because π is then contained in one face. So for (5.2) we only have to check that π has no neighbours except successive ones.

*Case 2a: a', b' are in the same face,* by reflection {y_i = r}. The face is a (d−1)-dimensional box {|y_m| ≤ r−1, m ≠ i}. Let π be a shortest path in it from a' to b' (at least two sites). Take u = a', v = the next site, v = u+τe_m, f = −e_i, and c ∈ {−2,0} such that |u_m+k₁τ| ≤ r−1 for k₁ = c,…,c+3; this is possible because u and v are in the face and r = 20. Then U ⊂ Int and N[U] ⊂ S₀. So N[U]∩Γ = ∅. All sites of π have level 0, so (1.1) gives N[U]∩π = {u,v}.

*Case 2b: a', b' are in opposite faces,* by reflection a'_i = r, b'_i = −r. Let π go straight from a' to the hyperplane {y_i = 0}, then on a shortest path in Int∩{y_i = 0}, then straight to b'. Neighbours in π are successive. Take u with u_i = 5 on the first straight part, v = u+e_i, c = −2, f = e_m or −e_m with m ≠ i, the sign such that |u_m+kf_m| ≤ r−1 for 1 ≤ k ≤ 6. On U we have 3 ≤ y_i ≤ 6, so U ⊂ Int, N[U] ⊂ S₀, and 2 ≤ y_i ≤ 7 on N[U]. So N[U]∩Γ = ∅, and N[U]∩π is contained in the first straight part, which has level 0. By (1.1) it is {u,v}.

*Case 2c: a', b' are in faces with different directions,* by reflection a'_i = r, b'_j = r, i ≠ j. Write sites as (y_i, y_j; the other coordinates): a' = (r,A;α), b' = (B,r;β), with |A|, |B| ≤ r−1, |α|, |β| ≤ r−1. Let π go straight from a' to (B,A;α), then on a shortest path with fixed y_i = B, y_j = A to (B,A;β), then straight to b'. All sites except a', b' are in Int. *Neighbours in π are successive:* (B+h,A;α) and (B,A+h';β) have distance h+h'+|α−β|₁, and (B+h,A;α), (B,A;ζ) have distance h+|α−ζ|₁; these are 1 only for successive sites.

- *(c1) B < −(r−7).* Take u = (0,A;α), v = (1,A;α), c = −2, f = ±e_j such that |A+kf_j| ≤ r−1 for 1 ≤ k ≤ 6. Then U ⊂ Int, N[U] ⊂ S₀, so N[U]∩Γ = ∅; −3 ≤ y_i ≤ 2 on N[U]. The sites of π outside the first straight part have y_i = B ≤ −14. The first straight part has level 0. So N[U]∩π = {u,v} by (1.1).
- *(c2) B ≥ −(r−7) and α ≠ β.* Take u = (B,A;α), v = the next site of π, v = u+τe_m, m ≠ i, j, f = −e_i, c as in case 2a. On U we have −(r−1) ≤ B−6 ≤ y_i ≤ B−1, so U ⊂ Int and N[U] ⊂ S₀, N[U]∩Γ = ∅. All sites of π have y_i ≥ B, that is level ≤ 0, so N[U]∩π = {u,v}.
- *(c3) B ≥ −(r−7), α = β, A ≥ −(r−7).* Take u = (B,A;α), v = u+e_i, f = −e_j, c = −2: U = {(B+k₁,A−k;α)}, −2 ≤ k₁ ≤ 1, 1 ≤ k ≤ 6. All sites of π have y_j ≥ A, that is level ≤ 0, so N[U]∩π = {u,v}. If B ≤ r−2, then U ⊂ Int and N[U]∩Γ = ∅. If B = r−1, then v = a', U ⊂ S₀ and N[U] ⊂ N[S₀], so N[U]∩Γ ⊂ {a,b}. Both a and b have level ≤ 0, that is a_j ≥ A and b_j ≥ A, so (1.1) shows a, b ∉ N[U]: a is a neighbour of a' = (r,A;α), and a ≠ a'−e_j because a'−e_j ∈ F; b is a neighbour of b', b'_j = r, so b_j ≥ r−1 ≥ A.
- *(c4) B ≥ −(r−7), α = β, A < −(r−7).* This is (c1) with a and b (and i and j) exchanged: u = (B,0;β), v = (B,1;β), f = ±e_i with |B+kf_i| ≤ r−1, c = −2; −3 ≤ y_j ≤ 2 on N[U], and the sites of π outside the last straight part have y_j = A ≤ −14.

This proves Lemma 2.1 for 21 ≤ |x| ≤ n−21. ∎

(d = 2: in case 2a the face is a segment, in case 2b the middle part is in a segment, and (c2) does not occur.)

## 6. Lemma 2.1 near 0: |x| ≤ 20

Let S = B(0,ρ), ρ = 28, n ≥ 100. Then B(x,7) ⊂ S ⊂ B_{n−1}. Let b be the last site of γ in N[S] (γ starts in S and ends outside N[S]); b ∈ N(S), and b has exactly one neighbour b' in the cube S. By symmetry b = b'+e_1, b'_1 = ρ. Let Γ be the part of γ from b to γ_m; Γ∩N[S] = {b}. Let π go from 0 on a shortest path in {y_1 = 0} to b'−ρe_1 and then straight to b'. Use Lemma 4.1 with x₀ = 0, r = ρ. Neighbours in π ∪ {b} are successive.

Take u = b'−10e_1, v = u+e_1, c = −2, f = ±e_2 such that |u_2+kf_2| ≤ ρ for 1 ≤ k ≤ 6. Then U ⊂ S, 15 ≤ y_1 ≤ 20 on N[U]; so b ∉ N[U] and, by (1.1), N[U]∩π = {u,v}. In ω' the open sites in N[S] are those of π and b. So {u,v} is good, u has exactly two open neighbours, and u is weak. V' contains the path π, Γ from 0 to ∂B_n. In V'∖{u} the component of 0 is the part of π before u, which does not meet ∂B_n. So u is mark-pivotal. ∎

## 7. Lemma 2.1 near ∂B_n: |x| ≥ n−20, x ∈ B_{n+7}

Let S = B(x,ρ)∩B_n, ρ = 28, n ≥ 100. S is a box ∏J_i, J_i = [x_i−ρ,x_i+ρ]∩[−n,n]; every J_i has at least 22 elements, because |x_i| ≤ n+7. We have B(x,7)∩B_n ⊂ S and 0 ∉ N[S]. By (4.1), γ visits S. Let a be the first site of γ in N[S]. Then a ∈ N(S)∩B_n, and a is not the last site of γ, so the part Γ of γ from 0 to a is in B_{n−1}. Γ∩N[S] = {a}, and a has exactly one neighbour a' in S. By symmetry a = a'−e_1. Then a'_1 = min J_1. As a ∈ B_{n−1}, we have a'_1 ≥ −n+2, so min J_1 = x_1−ρ. All other coordinates of a' are those of a, so they have absolute value ≤ n−1.

*The path π.* If x_1 ≥ n−20, then n ∈ J_1; let π go straight from a' in direction e_1 to the first coordinate n (at least 21 steps). Otherwise x_1 < n−20, and x_1 > −(n−20) because x_1−ρ ≥ −n+2. So there are m ≥ 2 and a sign τ with τx_m ≥ n−20, hence τn ∈ J_m; let π go from a' straight to a'+12e_1 and then straight in direction τe_m until the m-th coordinate is τn. Since a'_1+12 = x_1−ρ+12 < n and |a'_m| ≤ n−1, in both cases π ⊂ S, and exactly the last site of π is in ∂B_n. Neighbours in {a} ∪ π are successive, and a' is the only site of π that has a neighbour in Γ.

Take u = a'+5e_1, v = a'+6e_1, c = −2, f = ±e_2 such that a'_2+kf_2 ∈ J_2 for 1 ≤ k ≤ 6. Then U ⊂ S, and a'_1+2 ≤ y_1 ≤ a'_1+7 on N[U]. So a ∉ N[U], and N[U]∩π is in the first straight part of π and has level 0, so it is {u,v}. Use Lemma 4.1 with x₀ = x, r = ρ. In ω' the open sites in N[S] are those of π and a. So {u,v} is good, u ∈ B_{n−1}∖{0} has exactly two open neighbours and is weak. V' contains the path Γ, π from 0 to ∂B_n. A path in V'∖{u} from 0 to ∂B_n without repetitions visits π∖{u} by Lemma 4.1. The part of π after u has no neighbour in V'∖π and none in the part before u; the part before u has no site in ∂B_n and can be entered and left only through a. So there is no such path, and u is mark-pivotal. ∎

This proves Lemma 2.1 with n₀ = 100 and D = 70 (all changes are in B(x,35), B(0,43) ⊂ B(x,63) and B(x,43) in the three cases).

## 8. Statement 2

Let p = P(w₀ = max) ∈ [p_c, p_c+κ]; κ ≤ (1−p_c)/4 gives p < 1. By Claim M it is enough to show that for every π₀ > 0 property (Pl) has probability ≥ 1−π₀ for boxes b of some large side M. Let b* be the concentric cube of side 9M; every site of b has distance > 4M from the complement of b*. Put m = 4M−10. By Statement 1, with probability ≥ 1−M^de^{−cm}, no x₀ ∈ b is joined to ∂B(x₀,m) by an open path without good edges; choose M so that M^de^{−cm} ≤ π₀. Suppose this event occurs, and let s be a path that starts and ends outside b*, visits b, say in x₀, and is open in b*. The part of s from x₀ to its first site in ∂B(x₀,m) is an open path in b*, so it has a good edge {u,v}, a step of s. Let U = U_{f,c}(u,v) be the corresponding room. N[U] ⊂ B(u,7) ⊂ B(x₀,m+7) ⊂ b*; no open site different from u, v is in U or has a neighbour in U; u and v have the neighbours u+f, v+f in U; and (4.2) of part 5 (at least two longest passages) holds by the remark in the statement. This is (Pl). (The event of Statement 1 depends on the configuration in B(x₀,m+7) ⊂ b* only.) ∎

## 9. Checks and remarks

*Computer checks* (`code_blind_A/modify.cpp`, output `code_blind_A/output.txt`; exact integer arithmetic, the constants r = 20, ρ = 28, n = 100 of the proof).

- *Section 5 (geometry).* For given a, b ∈ N(S₀), a ≠ b, a ≁ b, the program builds π, {u,v}, f, c as in the text and checks (5.2) and N[U] ∩ ({a,b} ∪ π) = {u,v}, U ⊂ S₀. For d = 2 all pairs and all choices of a', b' were checked, for d = 3, 4, 5 random pairs, three quarters of them near corners. All cases occur; no failure.
- *Lemma 2.1 as a whole.* Random configurations with long straight pieces, crossings, hairpins whose two arms reach the box at one corner, and noise; marks with density 1/2. For pivotal x the program makes the changes of Sections 4–7 and checks directly: Γ ∪ π ⊂ V', V'∖π ⊂ V_x, u is weak, 0 is joined to ∂B_n in V(ω',Y') if Y'_u = 0 and not if Y'_u = 1. 2502 pivotal sites for d = 2, 12000 for d = 3, 5004 for d = 4; 1414 of them are not on γ and act only through weakness. All cases of Section 5 and the cases of Sections 6 and 7 occur. No failure. Two planted errors (a room in the wrong direction; marks near the box not reset) were detected.

*Special cases.*
- *Sites near 0 and near ∂B_n.* The ends of the path are never deleted, so 0 and the sites of ∂B_n carry no marks. Near 0 only the outer arm exists and near ∂B_n only the inner arm, so there is no corner problem; π contains 0, respectively ends in ∂B_n. Sites x outside B_n can be pivotal (they can influence weakness); they are included in Section 7. If x is near an edge or a corner of B_n, the box S = B(x,ρ)∩B_n is cut in several directions; the proof uses only that each side has at least 22 sites and that S contains a site of ∂B_n in some direction.
- *d = 2.* Case 1 is a = (21,19), b = (20,20), u = (20,19) (relative to x) and its mirror images. If a = (21,19), b = (19,21), then a' = (20,19), b' = (19,20), and π is the path a', (19,19), b' of three sites; its step from (19,19) to (20,19) is good, with the room below it (case c3 with A = B = r−1). So also here nothing has to be led into the box.
- *Why a cube does not suffice.* If S is a cube, both arms may have the same corner q of S as their only neighbour in S. The room at the edge from q to an arm would have a column outside the cube, and the sites next to this column can belong to the arms. For S₀ = N[Int] this column is in F.
- *Chords.* Deleting sites, not edges, keeps the graph an induced subgraph of Z^d, so a shortest path has no chords; this is used in (4.1).
- *The size of κ.* κ is extremely small, since N = |B(0,70)| is an exponent in C(p,s). Some upper bound on p is necessary: for p close to 1 good edges are rare (a good edge needs more than 20 closed sites near it), and the open sites percolate without them.
- *Statement 1 is not trivial:* for p > p_c, 0 is joined to ∂B_n by an open path with a probability that is bounded below. The statement says that these paths have good edges, except with exponentially small probability.

## 10. Literature (searched after 15:24 PT)

- M. Aizenman, G. Grimmett, *Strict monotonicity for critical points in percolation and ferromagnetic models*, J. Stat. Phys. 63 (1991) 817–835: the scheme of Section 3 (two parameters, Russo's formula, local modification) for essential enhancements.
- P. Balister, B. Bollobás, O. Riordan, *Essential enhancements revisited*, arXiv:1402.0834: the combinatorial lemma of the paper of 1991 is false in general, because of the corners; proofs for site percolation on Z² and Z³.
- T. S. Tomar, *Essential enhancements of site percolation in every dimension and on periodic lattices*, preprint, November 2026 (hexagon:2611.00465v2; title page and introduction seen, proofs not checked): announces the result for site percolation on Z^d for every d. So the remark in the statements file that the general case is open may be out of date. That paper is on enhancements and on θ > 0 below p_c; I saw no statement on exponential decay above p_c for a diminished model in the parts that I read. The paper is not used here.
- Exponential decay below p_c: M. V. Menshikov (1986); M. Aizenman, D. J. Barsky, Comm. Math. Phys. 108 (1987) 489–526. Russo's formula is standard.

Verdict: the method of Statement 1 is that of Aizenman and Grimmett; the explicit modification for this diminishment, in every dimension and with the corners, and the use for the number of maximal paths are new as far as I can tell (short search, two queries). Compared with the sheet N210: for d = 2 Statement 2 is contained in Theorem 1 there; for d ≥ 3 the value p = p_c is new, and for p_c < p ≤ p_c+κ the probability bound improves from exp(−δn^{(d−1)/d}) (Theorem 5 there) to e^{−δn}. No text from an older public copy of this repository appeared.
