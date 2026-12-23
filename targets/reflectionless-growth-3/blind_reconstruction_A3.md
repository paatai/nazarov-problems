Curated by Paata Ivanisvili

# Blind reconstruction A3 (level 1): arbitrary mass structures behind two atoms and on a half-line (N060)

## 1. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, existence | VALID | Section 5 |
| Theorem 1, uniqueness | VALID | Section 6 |
| Corollary 2, bijection | VALID | Section 7 |
| Theorem 3, every mass structure occurs on a half-line | VALID | Section 8 |
| Theorem 3, equivalent formulation with a nondecreasing map T | VALID | Section 8 |

No correction of the statements is needed. The proofs use the allowed facts (V), (P), (R), (W), the statements of `blind_statements_A.md`, and lemmas of my reports `blind_reconstruction_A.md` and `blind_reconstruction_A2.md` (quoted as A-3.2, A2-3.1, …).

**Status and times** (Pacific time, 22 December 2026). Statements file read 11:58 (md5 3fea3d49681bc2e55d0a2a3ffc222679). Level 1 throughout: `blind_hints_A3.md`, the constructor's reports, the sketch, audits, code of the folder and `reflectionless-growth-2` were not opened. The route was complete before any literature search. First version with complete proofs 12:31, revised 12:34; final version 12:37.

**Route in a few lines.** Cut the mass axis (0,∞) into small cells, keeping the intervals of S as cells, and solve the discrete half-line problem for the cell masses. A compactness proposition (Section 4) shows that the solutions converge: no mass escapes, because a gap estimate in L¹ excludes a confining linear field; and cells do not clump, because of the repulsion across a cut. The limit is k-reflectionless by (V) and has exactly the mass structure S. Uniqueness: by (W) a given solution is approximated in a window by discrete systems with a convex external field; the monotone-quotient lemma A-4.1 bounds them by the confined finite systems, whose limit is again a solution. So there is one solution whose quantile function dominates that of every other one, and the equation at the two atoms forces equality.

## 2. Conventions

The quantile function of ν (finite on (−∞,x]) is X_ν(s) = min{x : ν((−∞,x]) ≥ s}, s > 0; it is nondecreasing, left-continuous, and ν is the image of ds under X_ν. The mass structure of ν is the family of the maximal nondegenerate intervals (σ,σ′] on which X_ν is constant. φ, F_i, Φ_ν are as in reports A and A2; Φ_ν is defined up to an additive constant.

**Partitions adapted to S.** A partition of (0,∞) into cells (e,e′] (locally finite) is of class (S,n) if every S-interval of length ≥ 1/n that meets (0,n) is a cell and all other cells have length ≤ 1/n. Such partitions exist: only finitely many S-intervals of length ≥ 1/n meet (0,n), and the complement of their union is a finite union of intervals (u,u′], which can be subdivided. If 𝒫_n is of class (S,n), then
(P1) every S-interval is a cell of 𝒫_n for all large n;
(P2) for every A the largest length of the cells of 𝒫_n that meet (0,A) and are not S-intervals tends to 0.
Only (P1), (P2) will be used. For each A the lengths of the S-intervals that meet (0,A) are bounded (all but at most one are contained in (0,A)); so by (P2) the lengths of all cells that meet (0,A) are bounded by some C_A for large n.

If w^{(n)} = (w_0^{(n)}, w_1^{(n)}, …) are the cell lengths of 𝒫_n in their order, their sum is infinite, and Theorem 1(a) of the first statements file gives k-reflectionless measures ν_n = Σ_jw_j^{(n)}δ_{x_j^{(n)}}, x_0^{(n)} < x_1^{(n)} < … → ∞, unique up to increasing affine maps. X_n denotes the step function with the value x_j^{(n)} on the j-th cell; ν_n is the image of ds under X_n. N_n(x) = ν_n((−∞,x]).

## 3. Two estimates

Throughout, ν_n, X_n belong to partitions with (P1), (P2), and we assume
(N1) sup_n∫(1+|t|)^{−1−β}dν_n < ∞,
(N2) X_n(s_1) is bounded for some s_1 > 0.
By Helly's theorem, after passing to a subsequence, X_n(s) → X(s) ∈ [−∞,∞] for all s outside a countable set. Let s_− = inf{s : X(s) > −∞} ≤ s_1 ≤ s_* = sup{s : X(s) < ∞}. For fixed A, by monotonicity, limsup_nN_n(A) ≤ s_* if s_* < ∞, and N_n(A) is bounded in any case, since N_n(−A) < s_1 for large A and by (N1). By dominated convergence ν_n → ν_* vaguely, where ν_* is the image of ds|_{(s_−,s_*)} under X. After a further subsequence the limits τ(A) = lim_n∫_{|t|>A}|t|^{−1−β}dν_n exist for a dense set of A; let λ = β lim_{A→∞}τ(A) ≥ 0. The masses with t < −A contribute at most s_1A^{−1−β} for large A.

**Lemma 3.1 (no confining field).** (a) If s_* < ∞, then λ = 0. (b) If s_* = ∞, then λ = 0.

Proof. Let I = [A_0,A′] be an interval whose points lie in gaps of ν_n (this holds if A_0 ≥ x_0^{(n)}). By A2-3.1 (with λ = 0 there), if c_n is the constant value of Φ_{ν_n} on the atoms,
(3.1) ∫_I|Φ_{ν_n} − c_n|dx ≤ C_β|I|^{1−β}Σ(w_l+w_{l+1}), the sum over the gaps (x_l,x_{l+1}) that meet I.
On the other hand, for A″ ≥ 4A′ and x, y ∈ I,
(3.2) Φ_{ν_n}(x) − Φ_{ν_n}(y) = ∫_{|t|≤A″}[k(x−t) − k(y−t)]dν_n − (1+O(A′/A″))β(x−y)∫_{|t|>A″}|t|^{−1−β}dν_n.
(a) Fix A_0 ≥ 1 larger than sup X_n(s_1), let I = [A_0,A], A ≥ 2A_0. For large n, N_n(A) ≤ s_*+1. So the masses in (3.1) are those of atoms in (−∞,A], with total mass ≤ s_*+1, and that of the first atom beyond A, whose cell meets (0,s_*+2) and has length ≤ C. So the right side of (3.1) is ≤ CA^{1−β} with C independent of A. In (3.2) with A″ fixed and n large, N_n(A″) ≤ s_*+1, and ∫_I|x−t|^{−β}dx ≤ CA^{1−β} for all t; so the integral over I×I of the modulus of the first term is ≤ CA^{2−β}. Hence (1−CA/A″)βτ(A″)∬_{I×I}|x−y|dxdy ≤ CA^{2−β}. Let A″ → ∞: λA³ ≤ CA^{2−β}. Let A → ∞: λ = 0.
(b) Now X(s) is finite for s > s_−, X(s) → ∞ as s → ∞ (otherwise ν_* would have infinite mass in a bounded interval, against (N1)), and ν_* has restricted growth by (N1). Let s be a point where X_n(s) → X(s) = A, and I = [A_0,X_n(s)]. All gaps that meet I have both end points ≤ X_n(s), so the right side of (3.1) is ≤ CA^{1−β}N_n(X_n(s)), and limsup_nN_n(X_n(s)) ≤ ν_*((−∞,A]) + s_−= o(A^{1+β}) as A → ∞. So (3.1) is o(A²) in the limit n → ∞. The first term of (3.2) is estimated by ∫_{|t|≤4A}(|x−t|^{−β}+|y−t|^{−β})dν_n + CA∫_{4A<|t|≤A″}|t|^{−1−β}dν_n; its integral over I×I is, in the limit n → ∞, at most CA^{2−β}ν_*([−4A,4A]) + CA³∫_{|t|≥4A}|t|^{−1−β}dν_* = o(A³). So cλA³ ≤ o(A³), and λ = 0. ∎

**Lemma 3.2 (no clumping).** Let (σ,σ′), σ < σ′, be a maximal open interval in (s_−,s_*) on which X is constant. Then (σ,σ′] ∈ S.

Proof. Let X = x_* on (σ,σ′). *Case 1: there are s̄ ∈ (σ,σ′) and end points e_n of cells of 𝒫_n with e_n → s̄* (along a subsequence). Let 0 < ρ_0 ≤ 1/4. We claim that there is ρ_n ∈ [ρ_0,2ρ_0] with ∬_{|s−x_*|<ρ_n<|t−x_*|<1}|s−t|^{−β}dν_ndν_n ≤ C, C independent of n: the integral of the left side over ρ_n ∈ [ρ_0,2ρ_0] is ≤ ∬_{|s−x_*|,|t−x_*|<1}|s−t|^{1−β}dν_ndν_n ≤ C. Let G_1 (G_2) be the set of the atoms of ν_n with |x_j−x_*| < ρ_n whose cells lie to the left (right) of e_n, μ_1, μ_2 their masses; these are bounded above, and bounded below by a positive constant for large n because X_n → x_* on (σ,σ′). The averages of Φ_{ν_n} over G_1 and G_2 (with the masses as weights) are equal. The interactions inside G_1 and inside G_2 cancel. The atoms outside G_1∪G_2 with |t−x_*| < 1 contribute at most C(μ_1^{−1}+μ_2^{−1}) to the difference of the averages, those with |t−x_*| ≥ 1 at most C∫(1+|t|)^{−1−β}dν_n ≤ C. The interaction between G_1 and G_2 contributes to avg_{G_2}Φ − avg_{G_1}Φ the amount
(μ_2^{−1}+μ_1^{−1})Σ_{i∈G_2,j∈G_1}w_iw_j(x_i−x_j)^{−β} ≥ c r_n^{−β},
where r_n → 0 is such that the cells in (σ+η,e_n) and (e_n,σ′−η) (η fixed and small) have positions within r_n of x_*. So c r_n^{−β} ≤ C, a contradiction.
*Case 2: there is no such s̄.* Then for every small η the interval [σ+η,σ′−η] lies in one cell of 𝒫_n for all large n. Its length does not tend to 0, so by (P2) this cell is an S-interval J for large n; as S-intervals are disjoint, J does not depend on n and η, and (σ,σ′) ⊂ J = (u,u′]. X_n is constant on J, hence so is X, with the finite value x_*, so J ⊂ [s_−,s_*]. By maximality (u,u′) = (σ,σ′). ∎

## 4. Compactness

**Proposition 4.1.** In the situation of Section 3 suppose that s_− < s_* and that X is not constant on (s_−,s_*). Then s_* = ∞, ν_* is k-reflectionless and of infinite mass, ν_n → ν_* vaguely, and the maximal constancy intervals of X in (s_−,∞) are exactly the S-intervals contained in (s_−,∞).

Proof. By Lemma 3.1 λ = 0, so sup_n∫_{|t|>A}|t|^{−1−β}dν_n → 0 as A → ∞ (for each single n by restricted growth), and (V) shows that ν_* is k-reflectionless; ν_* ≠ 0. If s_* < ∞, then ν_* is finite, hence a single atom, and X is constant on (s_−,s_*), which was excluded. So s_* = ∞. If (u,u′] ∈ S, u ≥ s_−, then X_n is constant on it for large n, hence X is; the maximal constancy interval that contains it belongs to S by Lemma 3.2 and is therefore equal to (u,u′]. ∎

## 5. Theorem 1: existence

Let M = a_0+a_1 and S̃ = {(0,a_0], (a_0,M]} ∪ {M+J : J ∈ S}. Take partitions 𝒫_n of class (S̃,n), 1/n < min(a_0,a_1), n > M, and normalize ν_n by x_0^{(n)} = 0, x_1^{(n)} = 1; the masses there are a_0, a_1. The equation F_0 = 0 is
(5.1) a_0+a_1 = ∫_{(1,∞)}h dν_n, h(t) = (t−1)^{−β} − t^{−β} ≥ βt^{−1−β}.
So (N1) holds; X_n = 0 on (0,a_0], X_n = 1 on (a_0,M], so (N2) holds, s_− = 0 and X is not constant. By Proposition 4.1 ν_* is k-reflectionless, of infinite mass, finite on bounded sets, with the mass structure S̃. So ν_* has the atoms a_0δ_0 and a_1δ_1, and X(s) > 1 for s > M: ν_* = a_0δ_0 + a_1δ_1 + ν′ with ν′ carried by (1,∞) and with the mass structure S. ∎

## 6. Theorem 1: uniqueness

**Lemma 6.1.** Let k ≥ 1, w_0, …, w_k > 0. As H → ∞, P_j(w_0,…,w_k,H,H,H,…) → z_j for 0 ≤ j ≤ k, where z_j = (x_j^{(k)}−x_0^{(k)})/(x_1^{(k)}−x_0^{(k)}) is the normalized solution of the finite system of Theorem 1(d) (first statements file) for w_0, …, w_k.

Proof. Let D^H be the gaps of P(w_0,…,w_k,H,H,…), D_0^H = 1. By Theorem 1(d) D_i^H ≤ z_{i+1}−z_i for i ≤ k−1. By A-5.1 D_{i+1}^H ≥ cD_i^H for i ≤ k−2 with c independent of H. So D_i^H, i ≤ k−1, stay in a compact subset of (0,∞). The equation F_{k−1} = 0 gives Hφ(D_k^H;D_{k−1}^H) ≤ C, so D_k^H → ∞. Now F_i^{{0,…,k}}(D^H) = v_i^HD_i^H, i ≤ k−1, with v_i^H = βHΣ_{j>k}avg_{y∈[p_i,p_{i+1}]}(p_j−y)^{−1−β}; since p_j − y ≥ D_k^H → ∞ while y stays bounded, v_i^H/v_0^H → 1, and v_0^H ≤ w_0+w_1 by A-(P3). So every limit point D of D^H satisfies F_i(D) = αD_i, i ≤ k−1, with α ≥ 0. For k ≥ 1, α = 0 is impossible (for a finite system Σ_jw_jk(x_i−x_j) = const implies Σ_{i<j}w_iw_j|x_i−x_j|^{1−β} = 0). By A-3.2 D_i = z_{i+1}−z_i. ∎

**Lemma 6.2.** Let ν be as in Theorem 1 (ν = a_0δ_0+a_1δ_1+ν′ k-reflectionless, ν′ carried by (1,∞), of infinite mass, mass structure of ν equal to S̃), and let 𝒫_n be of class (S̃,n). For k ≥ 1 let Z_n^{(k)} be the step function on the first k+1 cells of 𝒫_n with the values z_j of Lemma 6.1 for the lengths of these cells. Let b > 1 be a point of finite upper density of ν, m = ν((−1,b]), and let k_n+2 be the number of cells of 𝒫_n that meet (0,m); assume that b is so large that k_n ≥ 1 for large n. Then (X_ν − Z_n^{(k_n)})^+ → 0 in L¹ on the union of the first k_n+1 cells.

Proof. b is not an atom, so m is not an interior point of an S̃-interval. Cut the last cell that meets (0,m) at m. We get partitions of (0,m) to which (W) applies with Ω = (−1,b] (ν has no mass near −1). Let q_0 < … < q_{k_n+1} be the minimizer. By (W) q_0 → 0, q_1 → 1, and the step functions Q_n with the values q_i converge to X_ν in L¹(0,m). For i ≤ k_n we have q_i < q_{k_n+1} ≤ b, and q_i ≥ q_0 > −1 for large n. So with c_i the cell lengths, for i ≤ k_n,
Σ_{l≤k_n,l≠i}c_lk(q_i−q_l) = V_n(q_i), V_n(y) = c − W^Ω(y) + c_{k_n+1}(q_{k_n+1}−y)^{−β}.
For y < y′ < b, V_n(y′)−V_n(y) = ∫_{(b,∞)}[(t−y′)^{−β}−(t−y)^{−β}]dν(t) plus the difference of the last term. So V_n is increasing and convex on (−∞,q_{k_n+1}), and the gaps d_i of q_0, …, q_{k_n} satisfy F_i(d) = v_id_i with 0 < v_0 ≤ v_1 ≤ …. By A-4.1, z_i ≥ (q_i−q_0)/(q_1−q_0) for i ≤ k_n. Since (Q_n−q_0)/(q_1−q_0) → X_ν in L¹(0,m), the claim follows. ∎

**Proof of uniqueness.** Let ν_1, ν_2 be two solutions for the same a_0, a_1, S, and 𝒫_n of class (S̃,n). Choose points b_r → ∞ of finite upper density for both measures (almost every b is such a point), and let k_n(r) be the smaller one of the two numbers k_n of Lemma 6.2 for b = b_r. Z_n^{(k)} is nonincreasing in k on the first cells (report A, Section 7, remark after (d)). So Lemma 6.2 gives for i = 1, 2 and every r: (X_{ν_i} − Z_n^{(k_n(r))})^+ → 0 in L¹ on the first k_n(r)+1 cells as n → ∞. The total length of these cells is for large n at least ℓ_r with ℓ_r → ∞ as r → ∞. (If the last cell in (0,m) is an S̃-interval, that of the last atom x_r ≤ b_r, then the length is about ν((−∞,x_r)), and x_r → ∞.) By a diagonal choice r(n) → ∞, with k_n = k_n(r(n)), these positive parts tend to 0 in L¹(0,A) for every A, and the first k_n+1 cells exhaust (0,∞). By Lemma 6.1 choose H_n so large that P_j(w̃^{(n)}), w̃^{(n)} = (the first k_n+1 cell lengths of 𝒫_n, H_n, H_n, …), differs from the corresponding value of Z_n^{(k_n)} by at most 1/n for all j ≤ k_n. The partitions with the cell lengths w̃^{(n)} satisfy (P1), (P2) for S̃. As in Section 5, (5.1) gives (N1), (N2), and Proposition 4.1 applies: along a subsequence P(w̃^{(n)}), as step functions, converge almost everywhere to X̂, where ν̂ = X̂_#ds is a solution of Theorem 1 for a_0, a_1, S. Moreover X̂ ≥ X_{ν_i} almost everywhere, i = 1, 2.
W_ν is constant ν-almost everywhere, hence equal at the two atoms 0 and 1 (which are isolated points of the support by (R)). For ν = ν̂ and ν = ν_i this is (5.1): a_0+a_1 = ∫_M^∞h(X_ν(s))ds. h is strictly decreasing on (1,∞), and X̂ ≥ X_{ν_i} > 1 on (M,∞). So h(X̂) = h(X_{ν_i}) and X̂ = X_{ν_i} almost everywhere. Hence ν_1 = ν̂ = ν_2. ∎

## 7. Corollary 2

*The map is well defined and has values in the stated set.* For ν = a_0δ_0+a_1δ_1+ν′ the support has the smallest element 0, and supp ν∖{0} ⊂ [1,∞) has the smallest element 1, which is an atom. An increasing affine map preserves this and k-reflectionlessness. *Injective:* p = p_0, b = p_1−p_0, a_0, a_1 and the mass structure S of ν′ are determined by ν. *Surjective:* let ν be in the stated set. p_0 is an isolated point of supp ν, so it is an atom, with mass a_0; let a_1 be the mass of p_1. ν has at least two points in its support, so it is not finite. It is finite on bounded sets (restricted growth). The image of ν under x → (x−p_0)/(p_1−p_0) is k-reflectionless and equal to a_0δ_0+a_1δ_1+ν′ with ν′ carried by (1,∞), finite on bounded sets and of infinite mass. Let S be its mass structure. By the uniqueness in Theorem 1, ν′ is the measure of Theorem 1 for (a_0,a_1,S). ∎

## 8. Theorem 3

**8.1. Normalization.** Let 𝒫_n be of class (S,n). Choose s_0 > 0 that is not an interior point of an S-interval and such that (0,s_0] ∉ S: if some (0,u′] ∈ S take any s > u′, otherwise any s > 0; if s is interior to an S-interval, let s_0 be its right end point, and s_0 = s otherwise. We may take s_0 as an end point of a cell of 𝒫_n. Each S-interval contained in (0,s_0] has length < s_0, and at most two have length ≥ s_0/2. So there is ε_0 ∈ (0,s_0/2] such that all of them have length ≤ s_0−ε_0; so for large n all cells in (0,s_0] have length ≤ s_0−ε_0. Let I be the set of the indices of these cells and ψ(x) = max(−1,min(x,1)).
By an affine normalization of ν_n we can achieve
(8.1) Σ_{i∈I}w_iψ(x_i) = 0, Σ_{i∈I}w_iψ(x_i)² = ε_0/2.
Indeed, let y_i be any solution, x_i = (y_i−m)/ℓ. For every ℓ > 0 there is m = m(ℓ) with the first equation; the set of these m is an interval, on which every ψ(x_i) is constant, so G(ℓ) = Σ_Iw_iψ(x_i)² is well defined and continuous. For small ℓ at most one atom of I has |x_i| < 1, so G(ℓ) ≥ s_0−(s_0−ε_0) = ε_0; and G(ℓ) → 0 as ℓ → ∞.

**8.2. (N1) and (N2).** The atoms j ∉ I lie to the right of all atoms of I, and some atom of I is ≥ 0. Let V(x)−V(y) = Σ_{j∉I}w_j[(x_j−x)^{−β}−(x_j−y)^{−β}]; V is increasing and convex to the left of these atoms. Since Φ_{ν_n} is constant on the atoms, (8.1) and the antisymmetry of k give
½Σ_{i,j∈I}w_iw_jk(x_i−x_j)(ψ(x_i)−ψ(x_j)) = Σ_{i∈I}w_iψ(x_i)(V(x_i)−V(0)).
The left side is ≤ s_0², because |x|^{−β}min(|x|,2) ≤ 2. On the right, ψ(x)(V(x)−V(0)) ≥ V′(−1)ψ(x)² by the convexity of V. So βΣ_{j∉I}w_j(1+x_j)^{−1−β} = V′(−1) ≤ 2s_0²/ε_0, which gives (N1). By (8.1) and monotonicity, |X_n| < 1 on (ε_0/2,s_0−ε_0/2), except possibly for the end points. This gives (N2), and s_− ≤ ε_0/2, s_* ≥ s_0−ε_0/2.

**8.3. The limit.** X is not constant on (s_−,s_*). Otherwise s_* < ∞ by (N1), and (s_−,s_*] ∈ S by Lemma 3.2; it meets (0,s_0), and s_0 is not interior to it, so it is contained in (0,s_0] and has length ≤ s_0−ε_0. But X = ±∞ on (0,s_−) and on (s_*,s_0), so |X_n| ≥ 1 there for large n (pointwise), and by (8.1) the set {s < s_0 : |X_n(s)| ≥ 1} has measure ≤ ε_0/2. So s_*−s_− ≥ s_0−ε_0/2, a contradiction. So Proposition 4.1 applies: s_* = ∞ and ν_* is k-reflectionless, of infinite mass, with ν_*((−∞,0]) < ∞.

**8.4. Lemma (divergence).** ∫_{t>1}t^{−β}dν_* = ∞.
Proof. Suppose not. Then, as R → ∞, ν_*((−∞,R]) = o(R^β), and Φ(x) = ∫k(x−t)dν_*(t) converges absolutely for ν_*-almost all x and equals a constant c (by (P); no renormalization is needed). For x ∈ ℝ with ν_*({x}) = 0 let Π(x) = ∬_{s<x<t}(t−s)^{−β}dν_*(s)dν_*(t). Then cν_*((−∞,x)) = −Π(x): integrate Φ = c over (−L,x); by (P) k(s−t) is absolutely integrable over (−L,x)² and its integral is 0 by antisymmetry; what remains is −∬_{−L<s<x<t}(t−s)^{−β}dν_*dν_* plus ∬_{t≤−L<s<x}(s−t)^{−β}dν_*dν_*. The average of the last term over L ∈ [Λ,Λ+1] is ≤ ν_*((−∞,−Λ])ν_*((−∞,x)) → 0 as Λ → ∞, so it tends to 0 along a sequence L → ∞. So c < 0. Pairs with t ≤ 4R contribute to ∫_R^{2R}Π(x)dx at most R^{1−β}ν_*((−∞,4R])², pairs with t > 4R at most CRν_*((−∞,2R])∫_{t>4R}t^{−β}dν_*. So for some x ∈ [R,2R], |c|ν_*((−∞,R]) ≤ Π(x) ≤ o(1)·ν_*((−∞,4R]). Hence ν_*((−∞,4R]) ≥ 4ν_*((−∞,R]) for all large R, and ν_*((−∞,4^mR_0]) ≥ c′4^m, which contradicts o(R^β). ∎

**8.5. Lemma (left edge).** inf_nx_0^{(n)} > −∞ (n in the subsequence).
Proof. Normalize Φ_n(x) = ∫[k(x−t) − k(−t)1_{|t|>1}]dν_n(t) and let c_n be its constant value on the atoms. c_n is bounded: let κ_0 = (ε_0/(2s_0))^{1/2} ≤ 1. By (8.1) some atom of I has |x_i| ≥ κ_0, some atom of I is ≥ 0 and some atom of I is ≤ 0. So I_1 = [0,κ_0] or I_1 = [−κ_0,0] lies between two atoms of I, whose masses are ≤ s_0, and so are the masses of all atoms between them. Hence ∫_{I_1}|Φ_n − c_n|dx ≤ C by A2-3.1, and ∫_{I_1}|Φ_n|dx ≤ C by (N1). Let Y ≥ 2, x < −Y and Far_x(y) = ∫_{t>x+1}[k(y−t) − k(−t)1_{|t|>1}]dν_n(t) − ∫_{t≤x+1,|t|>1}k(−t)dν_n(t) for y < x. For t > x+1, k(y−t) = −(t−y)^{−β} ≥ −(t−x)^{−β}. So for every T, uniformly in y < x < −Y,
Far_x(y) ≥ ∫_{1<t≤T}[t^{−β} − (t+Y)^{−β}]dν_n(t) − 2ν_n((−∞,1]).
Here ν_n((−∞,1]) and c_n are bounded. As n → ∞ and then Y → ∞ the integral has a lower limit ≥ ∫_{1<t<T}t^{−β}dν_*(t), which is as large as we like by 8.4 if T is large. So we can fix T and then Y such that Far_x(y) − c_n ≥ K for all y < x < −Y and all large n, where K will be chosen, depending only on β and s_0. Let m(x) = ν_n((−∞,x)). Integrating Φ_n = c_n over the atoms left of x (their mutual interaction cancels), we get for every x < −Y that is not an atom
(8.2) Π_n(x) := Σ_{x_i<x<x_j≤x+1}w_iw_j(x_j−x_i)^{−β} ≥ K m(x).
Let y_k = −Y−2+2^{−k}, δ_k = y_k−y_{k+1} = 2^{−k−1}, m_k = m(y_k), k ≥ 0. We average (8.2) over x ∈ [y_{k+1},y_k]. A pair i, j that contributes has x_i < y_k, x_j ≤ y_k+1 ≤ −Y, and its contribution to the average is ≤ w_iw_j(x_j−x_i)^{−β}min(1,(x_j−x_i)/δ_k). For fixed i we sum over j. If x_j < y_{k−1} (k ≥ 1), the factor is ≤ δ_k^{−β}; if y_{l+1} ≤ x_j < y_l with 0 ≤ l ≤ k−2, it is ≤ (y_{l+1}−y_k)^{−β} ≤ δ_{l+1}^{−β}; if x_j ≥ y_0, it is ≤ (y_0−y_1)^{−β} for k ≥ 1. For k = 0 the factor is ≤ δ_0^{−β}. The atoms left of −Y have total mass ≤ ε_0/2 ≤ s_0 by (8.1). So we get
K m_{k+1} ≤ m_k[C s_0 + 2^{(k+1)β}m_{k−1} + Σ_{l=0}^{k−2}2^{(l+2)β}m_l] (k ≥ 1), K m_1 ≤ C s_0m_0.
If m_l ≤ 4^{−l}s_0 for l ≤ k, the bracket is ≤ C′s_0 (because β < 1), so with K = 4C′s_0 we get m_{k+1} ≤ m_k/4. By induction m_k ≤ 4^{−k}s_0 for all k. Since y_k → −Y−2, there is no mass in (−∞,−Y−2). ∎

**8.6. Conclusion.** By 8.5 s_− = 0 and X is bounded below. By Proposition 4.1 the maximal constancy intervals of X are exactly the elements of S, so ν_* has the mass structure S. A translation moves its support into [0,∞). ∎

**8.7. The equivalent formulation.** Let μ be a positive measure on [0,∞), finite on bounded sets, of infinite mass, S its mass structure, ν the measure just constructed, G(x) = μ([0,x]), T = X_ν∘G (with X_ν(0) := X_ν(0+)). T is nondecreasing. We have {s : X_ν(s) ≤ y} = (0,N_ν(y)], and μ{x : T(x) ≤ y} = μ{x : G(x) ≤ N_ν(y)}; if N_ν(y) is not in the interior of an S-interval, this is N_ν(y), and it never is in the interior, since X_ν is constant on S-intervals. So T_#μ = ν. T is constant on no set of positive non-atomic mass and maps different atoms to different points, because the maximal constancy intervals of X_ν are exactly the S-intervals. So the atoms of T_#μ are the images of the atoms of μ, with the same masses and in the same order. Conversely, for a given S let X_0(r) = u′ if r ∈ (u,u′] ∈ S and X_0(r) = r if r > 0 lies in no S-interval; μ = (X_0)_#dr is finite on bounded sets, of infinite mass, and has the mass structure S. If T is as in the statement, then T_#μ is k-reflectionless, of infinite mass and supported in [T(0),∞). For an atom x of μ the set {x′ < x : T(x′) = T(x)} contains no atom and has no mass, so the mass interval of the atom T(x) of T_#μ is that of x; there are no other atoms. So T_#μ has the mass structure S. ∎

## 9. Numerical checks (evidence only, no part of a proof)

`code_blind_A/check_A3.py`, output `check_A3.txt`: a_0 = a_1 = 1, S = ∅ or S = {(1,2.5]}, β = 0.3 and 0.7, total mass m = 4 or 8 behind the two atoms, cells of length h = 1/2, 1/4, 1/8, 1/16, finite confined systems (the functions Z_n^{(k)} of Section 6), relative residuals ≤ 10^{−14}.
- For fixed m the positions at the masses s = 0.5, 2, 3 converge as h → 0; the differences are halved at each step (for example β = 0.3, S = ∅, m = 8, s = 2: 3.0717, 3.1896, 3.2476, 3.2762).
- All positions decrease when m grows, as the monotonicity in the number of atoms requires.

## 10. Literature

Searched 12:35–12:36, after the proofs of the three reports had been written; four searches and the texts they returned. No text from a copy of this repository appeared in the results.

Verdict: I did not find the statements in the literature (a short search, not a proof of novelty). The closest texts:
- B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa, The Riesz transform of codimension smaller than one and the Wolff energy, arXiv:1602.02821: for s ∈ (d−1,d) the measures m_d, ℋ^{d−1}|_L and Σ_{j∈ℤ}ℋ^{d−1}|_{L+jv} are given as examples of reflectionless measures, and a full description of the reflectionless measures is called "an interesting open problem".
- A. Georgakopoulos, M. N. Kolountzakis, On particles in equilibrium on the real line, Proc. Amer. Math. Soc. 145 (2017): identical particles on the whole line, repelling force a strictly decreasing function of the distance, finite one-sided forces. If a gap of maximal or minimal length exists, the configuration is an arithmetic progression (Theorem 1). This is the maximum principle for the gaps, here (P2) of report A.
- arXiv:2610.06944 (October 2026): identical particles, force |t|^{−s} with 1 < s ≤ 2: every equilibrium is an arithmetic progression. The proof uses recurrence of a random walk with long-range jumps. The paper says that s ≤ 1 is not covered.
In our problem 0 < β < 1: already for equally spaced points the one-sided forces are infinite and only their differences converge, and the corresponding random walk on equally spaced points is transient (jump probabilities of order |j|^{−1−β}). I found nothing on prescribed mass structures (Theorems 1 and 3).
