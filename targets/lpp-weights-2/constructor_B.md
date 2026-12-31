Curated by Paata Ivanisvili

# Many maximal paths: no integrability is needed (N211, Question 11.1 of paper/lpp-weights and Remark 8.1(2))

Version 2, 31 December 2026: version 1 was frozen at 06:18 PT (md5 613098489d485d256366652f0b0c903f) and passed a hostile audit (06:24 PT: valid; six cosmetic points, entered here; (2.2) and (6.1) are worded more exactly after remarks of one more reader). [P, …] = `paper/lpp-weights/main.pdf`, [A] = `constructor_A.md` in this folder. H(·) is the entropy function (natural logarithm).

**Theorem.** Let d ≥ 2 and let ν be ANY non-degenerate law on ℝ. The following are equivalent: (T1); (T2); ν has an atom and E e^{tω_0^+} < ∞ for some t > 0.

*Reduction.* By [A] every non-degenerate law with an atom and (M) satisfies (T2), and with (M′) also (T1); no integrability is used there. If E e^{t_0ω_0^+} < ∞ and E ω_0^− < ∞, then (M), (M′) are [P, Theorems 9.11, 9.13]. If ν has no atom, maximal paths are a.s. unique ([A]). So two things are left:
**B1.** If E e^{t_0ω_0^+} < ∞ for some t_0 > 0 and E ω_0^− = ∞, then (M) and (M′) hold.
**B2.** If E e^{tω_0^+} = ∞ for every t > 0 (nothing else is assumed), then (T1) fails, and the conclusion of (T2) fails for every β ∈ (0, 1−1/d).

Idea of B1. As E ω_0 = −∞, a typical portion of a fixed path has weight below −M times its length, for every M. A path of *good* sites (weight ≥ −M) next to it would be better. So a maximal path with few turns has linearly many long chords that are not bypassed by good paths; then there are contours of bad sites with linear total length, and this has a probability as small as we like, because bad sites have a small density.

## 1. Preparations for B1

Let E e^{t_0ω_0^+} < ∞, E ω_0^− = ∞. For M ≥ 0 let q_M = P(ω_0 < −M), so q_M → 0 as M → ∞. A site is *good* if ω_z ≥ −M, otherwise *bad*.

**1.1.** For every M there is c_M > 0 with P(Σ_{h=1}^kξ_h ≥ −Mk) ≤ e^{−c_Mk} for all k ≥ 1 and independent copies ξ_h of ω_0. *Proof.* Y = ω_0+M. As t ↓ 0, (E e^{tY}−1)/t → E Y = −∞ (monotone convergence on {Y < 0}, dominated convergence on {Y ≥ 0}). So E e^{tY} < 1 for some t ∈ (0,t_0]; Markov's inequality. ∎

**1.2.** Let ξ_1,…,ξ_N be independent copies of ω_0. A non-empty integer interval I ⊂ {1,…,N} is *atypical* if Σ_{h∈I}ξ_h ≥ −M|I|. Let ε ∈ (0,1], m_1 ≥ 2 with H(1/m_1) ≤ c_Mε/8, U the union of all atypical intervals of length ≥ m_1. Then P(|U| ≥ εN) ≤ e^{−c_MεN/4}. *Proof:* that of [P, Lemma 9.8], which uses only that disjoint intervals of total length ℓ are all atypical with probability ≤ e^{−cℓ}; here c = c_M by 1.1. ∎

**1.3 (planar picture).** Let π = (π_0,…,π_N) be a directed path in ℤ^d, π_0 = 0, i a direction, a the number of its steps e_i, b = N−a, γ_1,…,γ_b its other steps in their order; for l > b let γ_l = e_j with a fixed j ≠ i. Φ(p,r) = Σ_{l≤p}γ_l + r e_i, p, r ≥ 0, is injective (r is the i-th coordinate, p the sum of the others) and maps directed lattice paths of ℤ_+² to directed paths. π = Φ(π̂) for a directed path π̂ from (0,0) to (b,a). We give (p,r) the weight of Φ(p,r); these are i.i.d. From now on we work in the plane.

*Notation.* A site v = (p,r) has the level |v| = p+r and the height φ(v) = r−p (level+height even). g(h) = φ(π̂_h) is the profile. A dual vertex (p+½,r+½) has the level p+r+1 and the height r−p (level+height odd). A dual edge joins neighbouring dual vertices and separates two neighbouring sites; along it level and height change by ±1. **If one walks along a dual edge with v on the right-hand side and v′ on the left-hand side, then v′ ∈ {v+(1,0), v+(0,1)} if the step lowers the height (step down or to the right), and v′ ∈ {v−(1,0), v−(0,1)} if it raises the height (up or left).** (Down: v is west, v′ east. Right: v south, v′ north.)

Region: Q = {0,…,b}×{0,…,a} (for (M)) or Q = {(p,r) ∈ ℤ_+² : p+r ≤ N} (for (M′)). D = {v ∈ Q : φ(v) < g(|v|)}, the sites below (to the lower right of) π̂. K = D∪π̂.

## 2. The contour of a reachable set

Let 0 ≤ σ < N with π̂_{σ+1} = π̂_σ+(0,1). A = A_σ is the set of v ∈ D which can be reached from some π̂_h, h ≤ σ, by a directed path whose sites after the first one, v included, are good and in D. F = {π̂_h : h ≤ σ}∪A. Clearly

(2.1) if v ∈ F, v′ ∈ {v+(1,0), v+(0,1)} and v′ ∈ D∖F, then v′ is bad.

∂ = set of the dual edges that separate a site of F from a site of K∖F. The edge e between π̂_σ and π̂_{σ+1} is in ∂. Start at its left end and walk along ∂ with F on the right-hand side; at a vertex with four edges of ∂ turn right.

(2.2) *Upper vertices.* Call u = (p+½,r+½) upper if (p,r+1) ∉ K. Then all sites of K around u are on π̂, or (only for the triangle, on the level N) (p,r) is the only site of K around u; so no edge of ∂ other than e ends at u. *Proof.* If no site of Q is around u (p ≤ −2, r ≤ −2, or p > b or r > a for the rectangle), there is nothing to show. If p = −1, the sites of K around u are among (0,r), (0,r+1), which have the largest height on their levels in Q, so they are on π̂ if they are in K. If (p,r+1) ∉ Q and p ≥ 0: for the rectangle r = a, and (p,a), (p+1,a) again have the largest heights on their levels; for the triangle p+r = N, and only (p,r) can be in K, so there is no edge of K at u [this case is not needed]. If (p,r+1) ∈ Q is above π̂, let l = p+r+1, η = r−p: η+1 > g(l), so g(l) ≤ η−1 by parity, and g(l±1) ≤ η. The sites (p+1,r), (p,r), (p+1,r+1) have levels l, l−1, l+1 and heights η−1, η, η; if one of them is in K, its height is ≤ g, so it equals g, and the site is on π̂. ∎
The only edge of ∂ between two sites of π̂ is e. The left end of e is upper (its upper left neighbour has level σ and height g(σ)+2), its right end is not. So the walk starts at a vertex where e is the only edge of ∂, and after e it never visits an upper vertex. At a vertex whose four sites are in K the number of edges of ∂ is even and the walk can go on; successor and predecessor are unique, so no edge is used twice. So the walk ends at a vertex u = (p+½,r+½) that is not upper and has a site outside K. As (p,r+1) ∈ K, the sites (p,r), (p+1,r), (p+1,r+1) have heights ≤ g on their levels, so they are in K if they are in Q. Hence r = −1 (*bottom line*), or for the rectangle p = b (*right line*), or for the triangle p+r+1 = N. In the last case the sites are (p,r) on level N−1 and two sites on level N; **if F has no site on level N**, both edges are in ∂ or none, and the walk goes on (it comes from the left and turns down). So:

(2.3) *The walk ends on the bottom line or, for the rectangle, on the bottom line or the right line; for the triangle this is claimed only if F has no site on level N.*

*Contacts.* Consider a step after e that lowers the height, with v ∈ F on the right, v′ ∈ K∖F on the left. If v′ ∈ D, it is bad by (2.1). Otherwise v′ = π̂_{h′} with h′ > σ, and v ∉ π̂ (the only edge of ∂ between path sites is e), so v ∈ A, and v′ = v+(0,1), because v+(1,0) has height φ(v)−1 < g(|v|)−1 ≤ g(|v|+1). Call this a *contact* at h′. It is a step to the right that ends at π̂_{h′}+(½,−½).
**The contour Γ_σ is the part of the walk after the last contact, or after e if there is no contact.** Then:

(2.4) every height-lowering step of Γ_σ has a bad site of D on its left-hand side; every edge of Γ_σ has a site of D on at least one side;
(2.5) Γ_σ starts at π̂_σ+(½,½) (level σ+1, height g(σ)), or at π̂_{h′}+(½,−½) (level h′, height g(h′)−1) for a contact h′ > σ. So there are at most 2(N+1) possible starting vertices.

## 3. Contours and chords

A lower chord is c = (s,t), 0 ≤ s < t ≤ N, g(s) = g(t) = w =: w(c), g > w on (s,t) = {s+1,…,t−1} ([P, Definition 9.1]); the step after s is up, the step into t is to the right. Two lower chords have disjoint open intervals or are nested; those of the same height have disjoint open intervals. A dual vertex *belongs to* c if it has height w(c) and level in (s,t); it belongs to one chord at most.

(3.1) *A dual vertex of level s or t and height > w has no neighbouring site in D.* Let u = (p+½,r+½) have level s and height η ≥ w+1. Its sites have (level,height) = (s−1,η), (s+1,η), (s,η−1), (s,η+1), and g(s∓1) ≤ w+1 ≤ η, g(s) = w ≤ η−1. So none has height < g. The same for t. By parity a dual vertex of level s or t does not have height w.

(3.2) *Let s ≤ σ < t and let all contacts of the walk for σ be < t. Then Γ_σ starts at a level in (s,t) with height ≥ w, and it visits a vertex that belongs to c. Until the first such visit its levels are in (s,t) and its heights ≥ w. Every initial part of Γ_σ that ends at a height ≤ w contains such a visit.*
*Proof.* Start: level σ+1, height g(σ) ≥ w; here σ+1 < t, since the step after σ is up and the step into t is not. Or level h′ ∈ (s,t), height g(h′)−1 ≥ w. As long as the height is > w the walk cannot reach the levels s, t, by (3.1) and (2.4). On the bottom line a vertex (p+½,−½) with level p > s has height −1−p < −s ≤ w. On the right line a vertex (b+½,r+½) with level b+r+1 < t = p_t+r_t (π̂_t = (p_t,r_t), p_t ≤ b) has r < r_t−1 and height r−b < r_t−p_t = w. So by (2.3) the height must become w while the level is in (s,t). (For the triangle (3.2) is not used.) ∎

**Definition.** A lower chord (s,t) is *blocked* if there are no s_1 ≤ s, t_1 ≥ t and no directed path from π̂_{s_1} to π̂_{t_1} all of whose inner sites are good and in D. Then all contacts h′ of the walk for σ = s satisfy h′ < t: otherwise a good path in D from π̂_{s_1} to v, followed by π̂_{h′} = v+(0,1), would be such a path.

**Lemma 3.3.** Rectangle case. Let 𝒞 be a non-empty set of lower chords of π̂, r_0 the number of its minimal elements (for inclusion of the intervals), and 8q_M^{1/4} ≤ ½. Then P(all chords of 𝒞 are blocked) ≤ 2·8^{N+1}(8q_M^{1/4})^{|𝒞|−r_0}. Moreover r_0 ≤ number of turns of π.
*Proof.* The minimal chords c^j = (s^j,t^j), j = 1,…,r_0, have disjoint open intervals; we number them from left to right. Each contains a strict local maximum of g, which is a turn. Suppose that all chords of 𝒞 are blocked. Let Γ_j = Γ_{s^j}. By (3.2), Γ_j visits every c ∈ 𝒞 with c ⊇ c^j (contacts are < t^j ≤ t).
*Selection.* For j = 1,2,… let V_{j−1} be the set of the vertices of Γ″_1,…,Γ″_{j−1}, and call a chord *crossed* by V if a vertex of V belongs to it. 𝒟_j = {c ∈ 𝒞 : c ⊇ c^j, c not crossed by V_{j−1}}; this is a nested chain. If 𝒟_j = ∅, let Γ″_j be empty (j is not active). Otherwise let b_j be the largest chord of 𝒟_j, and let Γ″_j be the initial part of Γ_j up to the first vertex that belongs to b_j. By (3.2) Γ″_j visits all chords c with c^j ⊆ c ⊆ b_j, as it ends at height w(b_j) ≤ w(c). So at the end every chord of 𝒞 is crossed.
*The Γ″_j have no common vertices.* Let i < j be active, and let u be a common vertex. Write b_j = (s,t), w = w(b_j). By (3.2) u has level in (s,t) and height ≥ w. If b_j ⊇ c^i, then b_j, not crossed by V_{j−1} ⊃ V_{i−1}, is in 𝒟_i, hence c^i ⊆ b_j ⊆ b_i, and Γ″_i visits b_j: contradiction. So (s,t) and (s^i,t^i) are disjoint (c^i is minimal). Γ″_i starts at a level in (s^i,t^i), so outside (s,t), and visits u. Let u* be its last vertex before u whose level is not in (s,t); its level is s or t. By (3.1), (2.4) and parity its height is < w. So between u* and u, at levels in (s,t), it has height w somewhere: it visits b_j. Contradiction.
*Counting.* Let λ_j be the number of edges of Γ″_j, Λ = Σλ_j. The vertices visited belong to at least |𝒞| different chords, so Σ_{active}(λ_j+1) ≥ |𝒞| and Λ ≥ |𝒞|−r_0. Γ″_j starts at a height ≥ w(c^j) ≥ w(b_j), its final height; so at least half of its steps lower the height, and each of these has a bad site v′ ∈ D on its left. The edge of such a step is the left side of v′ (step down) or its lower side (step to the right), so each v′ occurs at most twice. Hence the Γ″_j determine at least Λ/4 different sites of D that are bad.
*Union bound.* The set of starting vertices (different for different j, because their levels lie in disjoint intervals) can be chosen in at most 4^{N+1} ways by (2.5), the numbers λ_j with sum Λ in at most 2^{Λ+N} ways (there are at most r_0 ≤ N active j), the steps in at most 4^Λ ways. So P ≤ Σ_{Λ≥|𝒞|−r_0}4^{N+1}2^{Λ+N}4^Λq_M^{Λ/4} ≤ 8^{N+1}Σ_{Λ≥|𝒞|−r_0}(8q_M^{1/4})^Λ. ∎

Upper chords (g < w inside) are treated by the reflection (p,r) ↦ (r,p); D is then replaced by the set of the sites above π̂.

## 4. Proof of (M)

Let β > 0, β′ = min(β,1/d). Constants, in this order: M with 8q_M^{1/4} ≤ ½ and (8q_M^{1/4})^{β′/8} ≤ 1/(8e); c_M from 1.1; ε = β′/4; m_1 ≥ 2 with H(1/m_1) ≤ c_Mε/8; m = m_1+1; c_* = min(1,c_Mε/4); κ ∈ (0,½] with κ ≤ β′/(2m), κ ≤ β′/8, κ ≤ c_*/4, H(κ)+κ ln(d−1) ≤ c_*/2.
Let x ∈ C_β, n = ‖x‖, and let π be a directed path from 0 to x with fewer than κn turns; N = n, i with x_i maximal. Then a = x_i ≥ n/d, b ≥ βn. By [P, Lemma 9.2(c), Lemma 9.3] π has at least β′n chords, and at most (m/2)κn ≤ β′n/4 of them have length < m. Let ξ_h = ω_{π_h}, 1 ≤ h ≤ n−1, U as in 1.2, R = {|U| < εn}, P(R^c) ≤ e^{−c_Mε(n−1)/4}. Different chords have different right ends t, so on R at most β′n/4 chords have t−1 ∈ U. So at least β′n/2 chords have length ≥ m and t−1 ∉ U; let 𝒞 be the set of the lower ones or of the upper ones among them, whichever is larger: |𝒞| ≥ β′n/4. 𝒞 and R are determined by the weights on π.
*If π is maximal, all chords of 𝒞 are blocked.* Otherwise there are (s,t) ∈ 𝒞, s_1 ≤ s, t_1 ≥ t and a directed path from π_{s_1} to π_{t_1} with t_1−s_1−1 good inner sites. Put it into π in place of the portion between π_{s_1} and π_{t_1}. By maximality Σ_{s_1<h<t_1}ω_{π_h} ≥ −M(t_1−s_1−1). So {s_1+1,…,t_1−1} is an atypical interval of length ≥ t−s−1 ≥ m_1 that contains t−1: t−1 ∈ U, a contradiction.
Blocking depends only on weights off π; so, given the weights on π (which determine 𝒞 and R), Lemma 3.3 applies by independence. With Lemma 3.3 and r_0 ≤ κn ≤ β′n/8: P({π ∈ Π_max^{(x)}}∩R) ≤ 2·8^{n+1}(8q_M^{1/4})^{β′n/8} ≤ 16e^{−n}. So P(π ∈ Π_max^{(x)}) ≤ 16e^{−n}+e^{−c_Mε(n−1)/4} ≤ 50e^{−c_*(n−1)}. There are at most d(d−1)e^{n(H(κ)+κ ln(d−1))}(n+1) such paths π, so the union bound gives P(some π ∈ Π_max^{(x)} has fewer than κn turns) ≤ 50e^{c_*}d(d−1)(n+1)e^{−c_*n/2} ≤ e^{−κn} for n large. ∎

## 5. Proof of (M′)

Constants: M with 4q_M^{1/4} ≤ e^{−4}; c_M; m_1 ≥ 2 with H(1/m_1) ≤ c_M/64; c_♯ = min(1,c_M/32); β ∈ (0,1/8] with β ≤ c_♯/4 and H(β)+β ln(d−1) ≤ c_♯/2. Let N = n−1 ≥ 8m_1, and let π = (π_0,…,π_N) be a directed path from 0 with x = π_N ∉ C_β, x_i > (1−β)N. Then b = N−x_i < βN, g(N) = a−b > 3N/4. Triangle case of Sections 1.3 and 2. Let ξ_h = ω_{π_h} (1 ≤ h ≤ N), R = {|U| < N/8}, P(R^c) ≤ e^{−c_MN/32} (1.2 with ε = 1/8).
Let w_1 = ⌊N/2⌋ and σ = max{h ≤ N : g(h) = w_1}; it exists, as g(0) = 0 ≤ w_1 < g(N), and g > w_1 after σ, so the step after σ is up. For h ≥ 7N/8 we have g(h) ≥ g(N)−(N−h) > 5N/8 > w_1, so σ < 7N/8.
Let π ∈ Π_max^{(n)} and let R hold. *A_σ has no site on level N:* otherwise a good path with N−h sites leads from some π̂_h, h ≤ σ, to level N. Together with π̂_0,…,π̂_h it gives a directed path with n sites from 0, and maximality of π gives Σ_{h<l≤N}ω_{π_l} ≥ −M(N−h). So {h+1,…,N} is atypical with length N−h > N/8 ≥ m_1, hence |U| > N/8: contradiction.
So by (2.3) Γ_σ ends on the bottom line, at height −1−p ≤ −1. It starts at a height ≥ w_1 by (2.5) (g(σ) = w_1; g(h′)−1 ≥ w_1 for h′ > σ). So it has λ ≥ w_1+1 ≥ N/2 edges, at least half of them lower the height, and as in Lemma 3.3 it determines at least λ/4 different bad sites of D. Union bound: P({π ∈ Π_max^{(n)}}∩R) ≤ 2(N+1)Σ_{λ≥N/2}4^λq_M^{λ/4} ≤ 4(N+1)e^{−2N} ≤ e^{−N} for N large. There are at most d·Σ_{k<βN}binom(N,k)(d−1)^k ≤ d·e^{N(H(β)+β ln(d−1))} such π. So P(some π ∈ Π_max^{(n)} ends outside C_β) ≤ 2d·e^{c_♯N/2−c_♯N} ≤ e^{−βn} for n large. ∎ This proves B1.

## 6. Proof of B2

Let E e^{tω_0^+} = ∞ for all t > 0, F̄(s) = P(ω_0^+ > s), I = ∫_0^∞F̄(s)^{1/d}ds. Suppose that the conclusion of (T2) holds for some β ∈ (0,1−1/d), with δ ∈ (0,1). Let x = x_n ∈ C_β be the balanced points, L the staircase path from 0 to x, C the set of its d−1 corners, and
A = max_{π:0→x}Σ_{z∈π∖C}ω_z^+ + Σ_{z∈L∖C}ω_z^−
as in [P, Section 8]; there it is shown, for every law: if ω_c > A for all c ∈ C, then L is the only maximal path; and A is independent of (ω_c)_{c∈C}.
*Lower tail.* Choose K ≥ 0 with q = P(ω_0 < −K) ≤ min(½,δ/8). E_L = {ω_z ≥ −K for all z ∈ L∖C} has probability ≥ (1−q)^n ≥ e^{−2qn} ≥ e^{−δn/4}. Given E_L the weights ω_z, z ∉ C, are independent, with law ν or ν(·|[−K,∞)), so P(ω_z^+ > s | E_L) ≤ 2F̄(s). So, given E_L, there are i.i.d. X_z ≥ 0 with P(X_z > s) = min(1,2F̄(s)) and ω_z^+ ≤ X_z for z ∉ C (coupling), and with G_n = the maximum of Σ_{z∈π}X_z over directed paths π in Λ_n:
(6.1) P(A ≤ y+Kn) ≥ e^{−δn/4}P(G_n ≤ y) for all y ≥ 0, so, since A is independent of (ω_c)_{c∈C}, P(|Π_max^{(x)}| = 1) ≥ e^{−δn/4}P(G_n ≤ y)P(ω_0 > y+Kn)^{d−1}.
*Case I < ∞.* Then ∫min(1,2F̄)^{1/d} < ∞, and [P, Corollary 2.2] gives E G_n ≤ C_1(n+1), so P(G_n ≤ 2C_1(n+1)) ≥ ½. Let C_3 = 2C_1+K. The bound P(ω_0 > s) ≤ e^{−cs} fails for arbitrarily large s, for every c > 0; so there are s_k → ∞, c_k → 0 with P(ω_0 > s_k) ≥ e^{−c_ks_k}. With n_k+1 = ⌊s_k/C_3⌋ (6.1) gives P(|Π_max| = 1) ≥ ½e^{−δn_k/4}e^{−(d−1)c_kC_3(n_k+2)} > e^{−δn_k} for large k: contradiction.
*Case I = ∞.* Let u_n = inf{s ≥ 0 : F̄(s) ≤ 1/(8(n+1)^d)}. F̄ is right-continuous and |Λ_n| ≤ (n+1)^d, so P(max_{Λ_n}X_z > u_n) ≤ ¼, and G_n ≤ (n+1)u_n with probability ≥ ¾. Put v_n = u_n+K+1, non-decreasing in n. (6.1) with y = (n+1)u_n and the assumed bound P(|Π_max| = 1) ≤ e^{−δn} give ¾e^{−δn/4}F̄((n+1)v_n)^{d−1} ≤ e^{−δn}, hence, with c = δ/(2(d−1)) and n_0 so large that the factor 4/3 is absorbed,
(6.2) F̄((n+1)v_n) ≤ e^{−cn} for all n ≥ n_0.
We show that (6.2) implies I < ∞, a contradiction. Enlarge n_0 so that the numbers n_{k+1}+1 = ⌊(e^{cn_k}/8)^{1/d}⌋, k ≥ 0, satisfy n_{k+1}+2 ≥ (n_k+2)² (possible: the right side is exponential in n_k). By (6.2) F̄((n_k+1)v_{n_k}) ≤ e^{−cn_k} ≤ 1/(8(n_{k+1}+1)^d), so u_{n_{k+1}} ≤ (n_k+1)v_{n_k} and v_{n_{k+1}} ≤ (n_k+2)v_{n_k} (as v ≥ K+1). Hence v_{n_k} ≤ v_{n_0}∏_{i<k}(n_i+2) ≤ v_{n_0}(n_k+2), because the exponents ½+¼+… add up to at most 1. Let V_k = (n_k+2)v_{n_k} ≤ v_{n_0}(n_k+2)². For n_k ≤ n ≤ n_{k+1} we have v_n ≤ v_{n_{k+1}} ≤ V_k, so F̄((n+1)V_k) ≤ e^{−cn}, that is
F̄(s) ≤ e^{−c(s/V_k−2)} for (n_k+1)V_k ≤ s ≤ (n_{k+1}+1)V_k.
For (n_{k+1}+1)V_k ≤ s ≤ (n_{k+1}+1)V_{k+1} we use F̄(s) ≤ e^{−cn_{k+1}}. So
I ≤ (n_0+1)V_0 + Σ_k[(d/c)V_ke^{−c(n_k−1)/d} + (n_{k+1}+1)V_{k+1}e^{−cn_{k+1}/d}] < ∞,
since V_k is at most quadratic in n_k and n_k increases at least quadratically. Contradiction. So the conclusion of (T2) fails for this β.
*(T1).* The same proof with C = {(n−1)e_1}, L the straight path with n sites, and one factor P(ω_0 > ·) in place of d−1 ([P, proof of Proposition B(i)]). ∎
