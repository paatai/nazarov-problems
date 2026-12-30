Curated by Paata Ivanisvili

# N223: blind reconstruction (definability in an o-minimal structure)

Started: Tuesday 29 December 2026, 23:08 PT

**Verdict: PROVED, at level 1, as stated** (all n ≥ 2; dichotomy, (N), constant c(n), no growth condition). Only the statements file was read. No statement was changed.

| Part | Result | Where |
|---|---|---|
| (α) or (β) | PROVED | Lemma 1, Proposition 2 |
| (α): N^{1/2} for all real N ≥ N₀ and all b | PROVED | Proposition 2 |
| (N) with c(n) in case (α) | PROVED | end of Section 2 |
| (N) with c(n) in case (β) | PROVED | Lemmas 3–5, Proposition 6 |

Idea. If a piece of the boundary between W and its complement is curved, test the smoothed indicator with a difference of two layers along this piece; the second derivative test gives N^{1/2}. Otherwise W is a polyhedron up to lower-dimensional sets. Then test with sums of products of dyadic odd bumps in skew coordinates at a flag of faces; about (ln N)ⁿ/n! scales each contribute an integer ≠ 0, and the lower-dimensional sets contribute only O(2^{−j_n}) at each scale by uniform finiteness.

## 0. Conventions and tools

D_A(x) = Σ_{k∈A} e(k·x), ‖A‖ = ∫_{[0,1)ⁿ}|D_A|. Fourier transform: f̂(ξ) = ∫ f(y)e(−ξ·y)dy. "Definable" refers to a fixed o-minimal expansion of the real field in which W is definable. Used facts (van den Dries, *Tame topology and o-minimal structures*, 1998 = [D]; van den Dries–Miller, Duke Math. J. 84 (1996), 497–540 = [DM]):

- (O1) C²-cell decomposition: ℝⁿ is a finite disjoint union of C² cells such that each of finitely many given definable sets is a union of cells ([D, Ch. 3, (2.11)]; for class C^p, p < ∞, see [D, Ch. 7, §3] and [DM, Section 4]). An (n−1)-dimensional cell is a connected C² hypersurface.
- (O2) dim(cl X∖X) < dim X for definable X ≠ ∅ ([D, Ch. 4, (1.8)]).
- (O3) In a definable family (F_λ) the number of connected components of F_λ is bounded uniformly in λ ([D, Ch. 3, (3.6)]).
- (O4) {λ : dim F_λ = d} is definable, and dim is additive on fibres ([D, Ch. 4, (1.5)]).

## 1. The geometric alternative

Let W be as in the Theorem and let 𝒞 be a C²-cell decomposition of ℝⁿ that partitions W. For an (n−1)-cell S let S° be the set of p ∈ S that have a neighbourhood which meets no cell of dimension ≤ n−1 except S. If C ≠ S is a cell with dim C ≤ n−1, then S∩cl C = S∩(cl C∖C), because S∩C = ∅; by (O2) its dimension is ≤ n−2. So S° is relatively open in S and dim(S∖S°) ≤ n−2.

Let p ∈ S°. A small neighbourhood B of p is divided by S into two connected open sides B⁺, B⁻. They are covered by the disjoint open cells, so each side lies in one open cell. Hence W contains B⁺ or is disjoint from B⁺, and the same for B⁻. Call p a *jump point* if W contains exactly one of the two sides. The jump points of S form a relatively open definable subset of S.

**Lemma 1.** If the second fundamental form of S vanishes at every jump point of S, for every (n−1)-cell S, then (β) holds.

*Proof.* The set of jump points of S has finitely many components (O3). On such a component T the hypersurface is locally a graph x_n = g(x′) with D²g ≡ 0; so g is locally affine, and T lies in one hyperplane, because T is connected. So all jump points lie in finitely many hyperplanes H₁,…,H_m. Let Q be a component of ℝⁿ∖⋃H_i; it is open and convex. *Claim: dim(Q∩W) ≤ n−1 or dim(Q∖W) ≤ n−1.* Suppose that Q∩W contains a ball B₁ and Q∖W contains a ball B₂. Let Z be the union of all cells of dimension ≤ n−2 and of all S∖S°; dim Z ≤ n−2. Fix y ∈ B₂ in an open cell. The set {y+s(z−y) : z ∈ Z, s ≥ 1} has dimension ≤ n−1, so there is x ∈ B₁ outside of it, in an open cell. The segment [x,y] lies in Q and does not meet Z. Each point q of it lies in an open cell, or in some S° and is no jump point. Let χ(q) = 1_W(q) in the first case, and let χ(q) ∈ {0,1} be the common value of 1_W on the two sides of S at q in the second case. χ is locally constant on [x,y]: near q ∈ S° all points of the segment lie on one of the two sides, or on S° itself, where the sides are the same. So χ is constant, but χ(x) = 1, χ(y) = 0, a contradiction.
Let P be the union of those Q with dim(Q∖W) ≤ n−1. Then W△P has dimension ≤ n−1. P is a finite union of open convex polyhedra. Each Q ⊂ P lies in cl W, so P is bounded. An open ball in W meets some Q in an open set; this Q is contained in P by the claim. So P has interior points. ∎

## 2. A curved piece of the boundary gives N^{1/2}

**Proposition 2.** Suppose that some jump point p of some (n−1)-cell S is a point where the second fundamental form of S does not vanish. Then (α) holds.

*Proof.* Let ν be the unit normal of S at p, and use orthonormal coordinates (x′,x_n) ∈ ν^⊥×ℝ with origin p. After replacing ν by −ν if necessary, there is ρ > 0 such that, with Z = {|x′| < 3ρ, |x_n| < 3ρ},

S∩Z = {x_n = g(x′)}, Z∩{x_n < g(x′)} ⊂ W, Z∩{x_n > g(x′)}∩W = ∅, g ∈ C², g(0) = 0, ∇g(0) = 0, |∇g| ≤ ½.

As D²g(0) ≠ 0, there are a unit vector e, κ > 0 and ρ₁ ≤ ρ with |∂_e²g(x′)| ≥ κ for |x′| < ρ₁. Fix a ∈ C_c^∞({|x′| < ρ₁}), a ≥ 0, ∫a = 1.

(i) *van der Corput.* For all ζ′ ∈ ν^⊥ and ζ_n ≠ 0, |I(ζ′,ζ_n)| ≤ C_W|ζ_n|^{−1/2}, where I(ζ′,ζ_n) = ∫a(x′)e(−ζ′·x′−ζ_n g(x′))dx′. Indeed, on each line x₀′+se the support of a lies in an interval on which the phase is C² with second derivative of absolute value ≥ κ|ζ_n|. The second derivative test (Stein, *Harmonic Analysis*, Ch. VIII, §1.2, Prop. 2 and its corollary, k = 2) bounds the integral over the line by C(κ|ζ_n|)^{−1/2}∫|∂_e a|ds; integrate over x₀′.

(ii) *The smoothed indicator.* Let φ be a real Schwartz function with φ̂ ∈ C_c^∞({|ξ| < ½}), φ̂(0) = 1, 0 ≤ φ̂ ≤ 1. Let A = ℤⁿ∩(NW+b) and G(y) = Σ_{k∈A}φ(y−k). Then Ĝ(ξ) = φ̂(ξ)D_A(−ξ), so ‖Ĝ‖_{L¹(ℝⁿ)} ≤ ∫_{|ξ|<1/2}|D_A(−ξ)|dξ ≤ ‖A‖. By Poisson's formula Σ_{k∈ℤⁿ}φ(y−k) = φ̂(0) = 1 for all y. Let τ(R) = sup_yΣ_{k∈ℤⁿ,|k−y|≥R}|φ(y−k)|; τ(R) → 0. Fix R ≥ 2 with τ(R) ≤ ¼. If all lattice points of the ball D(y,R) belong to A, then |G(y)−1| ≤ ¼; if none does, then |G(y)| ≤ ¼.

(iii) *The test function.* Let θ ∈ C_c^∞((−1,1)), θ ≥ 0, ∫θ = 1, and for y = Np+b+(x′,x_n)

η(y) = a(x′/N)·[θ(x_n−Ng(x′/N)+2R) − θ(x_n−Ng(x′/N)−2R)].

Let y be in the support of the first term. For |z−y| ≤ R, with z = Np+b+(z′,z_n), we have z_n−Ng(z′/N) ≤ −2R+1+|z_n−x_n|+½|z′−x′| ≤ −2R+1+1.12R < 0. For N ≥ N₀(W) also |z′|, |z_n| < 3ρN. So D(y,R) ⊂ NW+b and |G(y)−1| ≤ ¼. In the same way D(y,R)∩(NW+b) = ∅ and |G(y)| ≤ ¼ on the support of the second term. Hence ∫Gη ≥ ¾N^{n−1}−¼N^{n−1} = ½N^{n−1}.

(iv) *The transform of η.* With ξ = (ξ′,ξ_n) and x′ = Nw, |η̂(ξ)| = N^{n−1}|I(Nξ′,Nξ_n)|·|θ̂(ξ_n)|·|e(2Rξ_n)−e(−2Rξ_n)|. The last factor is 2|sin 4πRξ_n| ≤ 2(4πR|ξ_n|)^{1/2}. By (i) |η̂(ξ)| ≤ N^{n−1}C_W(N|ξ_n|)^{−1/2}·2(4πR|ξ_n|)^{1/2} ≤ C_W′N^{n−3/2} for all ξ.

(v) By Parseval ½N^{n−1} ≤ |∫Gη| ≤ ‖Ĝ‖₁‖η̂‖_∞ ≤ ‖A‖C_W′N^{n−3/2}. So ‖A‖ ≥ cN^{1/2} with c = 1/(2C_W′), for all real N ≥ N₀ and all b. Neither c nor N₀ depends on b. ∎

By Lemma 1 and Proposition 2 at least one of (α), (β) holds. In case (α) also (N) holds, with every constant (N₀ depends on the constant and on W), because N^{1/2} grows faster than (ln N)ⁿ.

## 3. Lattice points near lower-dimensional definable sets

**Lemma 3.** Let (F_λ)_{λ∈Λ} be a definable family of subsets of ℝⁿ, n ≥ 1, with dim F_λ ≤ n−1 for all λ. There is a constant C such that for all λ and all L₁,…,L_n ≥ 1 at most C·(L₁⋯L_n)/min_iL_i of the cubes k+[0,1]ⁿ, k ∈ ℤⁿ, meet F_λ∩B_L, where B_L = ∏[−L_i,L_i].

*Proof.* Induction on n. For n = 1 the sets F_λ are finite with at most C₀ points (O3), and a point lies in at most two intervals. Let n ≥ 2. For i ≤ n and m ∈ ℝ let F_{λ,i,m} ⊂ ℝ^{n−1} be the slice of F_λ by {x_i = m}. By (O4) the set of (λ,m) with dim F_{λ,i,m} = n−1 is definable, and for fixed λ it contains only finitely many m, since dim F_λ ≤ n−1; by (O3) at most C₁, uniformly in λ. For the family of all slices of dimension ≤ n−2 let C₂ be the constant of the induction hypothesis (maximum over i).
Let Q be a cube of the grid that meets F_λ∩B_L. If F_λ∩B_L does not meet ∂Q, then Q contains a connected component of F_λ∩B_L. By (O3), applied to the family with parameters (λ,L), there are at most C₃ such cubes, and C₃ ≤ C₃∏L_i/min L_i. Otherwise F_λ∩B_L meets a facet of Q. This facet is a unit cube of dimension n−1 in a hyperplane {x_i = m}, m ∈ ℤ, |m| ≤ L_i, and it belongs to two cubes Q. If dim F_{λ,i,m} ≤ n−2, then at most C₂∏_{l≠i}L_l/min_{l≠i}L_l facets in this hyperplane are met; there are at most 3L_i values of m, so together at most 3C₂∏L_l/min_{l≠i}L_l ≤ 3C₂∏L_l/min_lL_l. For each of the at most C₁ other values of m the number of facets is at most ∏_{l≠i}(2L_l+2) ≤ 4^{n−1}∏L_l/L_i ≤ 4^{n−1}∏L_l/min_lL_l. Sum over i. ∎

## 4. Dual functions

Fix once and for all an odd function ψ ∈ C_c^∞(ℝ), depending on nothing, with ψ ≥ 0 on (0,∞), supp ψ ⊂ {½ ≤ |t| ≤ 2}, ∫₀^∞ψ = 1. Let ψ_j(t) = 2^{−j}ψ(2^{−j}t). For a basis ω = (ω₁,…,ω_n) of ℝⁿ let Ω be the matrix with the columns ω_i, and let t(y) = Ω^{−1}y, so y = Σt_i(y)ω_i.

**Lemma 4.** There are c₀ = c₀(n) > 0 and J₀ = J₀(ω) such that for all finite A ⊂ ℤⁿ, all u ∈ ℝⁿ and all finite 𝒥 ⊂ {j ∈ ℤⁿ : j_i ≥ J₀ for all i}

‖A‖ ≥ c₀|det Ω|^{−1} Σ_{j∈𝒥} |σ_j(A)|, σ_j(A) = Σ_{k∈A}∏_iψ_{j_i}(t_i(k−u)).

*Proof.* Let ψ̌(s) = ∫ψ(t)e(ts)dt. It is a Schwartz function with ψ̌(0) = 0. So |ψ̌(s)| ≤ C min(|s|,|s|^{−n−1}), and Φ(s) := Σ_{j≥0}|ψ̌(2^js)| ≤ C_n min(1,|s|^{−n−1}). Let h_j(x) = |det Ω|∏_iψ̌(2^{j_i}ω_i·x). With s = Ωᵀx we have x·y = s·t(y), so ĥ_j(y) = ∏_iψ_{j_i}(t_i(y)). For numbers a_j with |a_j| = 1 let H(x) = e(u·x)Σ_{j∈𝒥}a_jh_j(x) and g(x) = Σ_{m∈ℤⁿ}H(x+m). Then g is ℤⁿ-periodic with Fourier coefficients ĝ(k) = Σ_ja_jĥ_j(k−u), so Σ_{k∈A}ĝ(k) = Σ_ja_jσ_j(A), and

|Σ_ja_jσ_j(A)| = |∫_{[0,1)ⁿ}g(x)D_A(−x)dx| ≤ ‖g‖_∞‖A‖, |g(x)| ≤ |det Ω|Σ_{m∈ℤⁿ}∏_iΦ(2^{J₀}ω_i·(x+m)).

The points s = Ωᵀ(x+m), m ∈ ℤⁿ, form a translate of a lattice; let d = d(ω) > 0 be its minimal distance. At most one of them lies in {|s| < d/2}, and its term is at most C_nⁿ. For the others max|s_i| ≥ |s|/√n, so the term is at most C_nⁿ(2^{J₀}|s|/√n)^{−n−1}, and Σ_{|s|≥d/2}|s|^{−n−1} ≤ C(ω), uniformly in x. So the sum of these terms is at most C_nⁿ if J₀ = J₀(ω) is large. Hence ‖g‖_∞ ≤ 2C_nⁿ|det Ω|. Choose a_j such that a_jσ_j(A) = |σ_j(A)|; c₀ = 1/(2C_nⁿ). ∎

## 5. Flags of a polyhedron

**Lemma 5.** Let P be a bounded polyhedron with interior points. There are v ∈ ℝⁿ, a basis ω of ℝⁿ, numbers K ≥ 1, r > 0 and p_ε ∈ {0,1}, ε ∈ {±1}ⁿ, with
(a) 1_P(v+Σt_iω_i) = p_{sgn t} for all t with 0 < |t_n|, K|t_{i+1}| ≤ |t_i| for i < n, and |t₁| ≤ r;
(b) Δ := Σ_εε₁⋯ε_n p_ε ≠ 0. (Δ is an integer, so |Δ| ≥ 1.)

*Proof.* P is a Boolean combination of half-spaces with boundary hyperplanes H_m = {λ_m·y = c_m}, m ≤ M.
(a) holds for every v and every basis ω, with suitable K, r, p_ε: if v ∉ H_m, then λ_m·y−c_m has a constant sign for |t₁| ≤ r, r small, K ≥ 1. If v ∈ H_m, let i₀ be the least i with λ_m·ω_i ≠ 0. Then λ_m·y−c_m = Σ_{i≥i₀}t_iλ_m·ω_i, and |t_i| ≤ K^{−(i−i₀)}|t_{i₀}|. So for large K the sign is that of t_{i₀}λ_m·ω_{i₀}, and it depends on sgn t only.
(b) More generally: *let 𝓗 be a finite set of affine hyperplanes in an affine space V of dimension n ≥ 1, and let f : V∖⋃𝓗 → ℤ be constant on each component, zero on the unbounded components, and f ≢ 0. Then there are v and ω with Δ(f;v,ω) := Σ_εε₁⋯ε_n f(v+Σε_iτ_iω_i) ≠ 0 whenever 1 ≫ τ₁ ≫ … ≫ τ_n > 0* (this means τ₁ ≤ r, τ_{i+1} ≤ τ_i/K; by (a) these points lie off ⋃𝓗 and the values do not depend on τ).
n = 1: f has a jump at some point v; take ω₁ = 1.
n ≥ 2: choose a point where f ≠ 0 and a point in an unbounded component such that the segment between them does not meet the intersections H∩H′ of two different elements of 𝓗. So f changes at a point y₀ of the segment that lies on exactly one H ∈ 𝓗. Let ω_n be a vector that is not parallel to H, and for y ∈ H off the other hyperplanes let f_H(y) = f(y+0ω_n)−f(y−0ω_n). Then f_H(y₀) ≠ 0. f_H is constant on the components of H∖⋃𝓗_H, where 𝓗_H is the set of the (n−2)-dimensional sets H′∩H. If such a component is unbounded, then the two components of V∖⋃𝓗 on its two sides are unbounded, so f_H = 0 there. By induction there are v ∈ H and a basis ω₁,…,ω_{n−1} of the direction space of H with Δ(f_H;v,ω₁,…,ω_{n−1}) ≠ 0. Then ω₁,…,ω_n is a basis, and for τ_n ≪ τ_{n−1}
Δ(f;v,ω) = Σ_{ε′}ε₁⋯ε_{n−1}[f(y_{ε′}+τ_nω_n)−f(y_{ε′}−τ_nω_n)] = Δ(f_H;v,ω₁,…,ω_{n−1}) ≠ 0, y_{ε′} = v+Σ_{i<n}ε_iτ_iω_i ∈ H.
Apply this to V = ℝⁿ, 𝓗 = {H_m}, f = 1_P. It is constant on the components (all signs are constant there), zero on unbounded components because P is bounded, and f ≢ 0 because P has interior points. ∎

## 6. Case (β): (N) with a constant c(n)

**Proposition 6.** Let W be definable and bounded, and let P be a bounded polyhedron with interior points with dim(W△P) ≤ n−1. Then ‖ℤⁿ∩(NW+b)‖ ≥ c(n)(ln N)ⁿ for all real N ≥ N₀(W) and all b ∈ ℝⁿ, with c(n) = c₀(n)/(4·n!).

*Proof.* Take v, ω, K, r, Δ from Lemma 5 for P. Put E = W△P, u = Nv+b, A = ℤⁿ∩(NW+b). Constants C below depend on W, P, ω, but not on N, b, j. Let κ ∈ ℕ with 2^{κ−2} ≥ K, let j_* ≥ max(J₀(ω),0), and call j ∈ ℤⁿ *admissible* if

j_n ≥ j_*, j_i ≥ j_{i+1}+κ (i < n), 2^{j₁+1} ≤ rN.

For X ⊂ ℝⁿ let σ_j(X) = Σ_{k∈ℤⁿ∩X}∏_iψ_{j_i}(t_i(k−u)). For k ∈ ℤⁿ we have (k−b)/N = v+Σ(t_i/N)ω_i with t = t(k−u).

*Main term.* If the product is not 0, then 2^{j_i−1} ≤ |t_i| ≤ 2^{j_i+1}; so K|t_{i+1}| ≤ 2^{κ−2}2^{j_{i+1}+1} ≤ 2^{j_i−1} ≤ |t_i| and |t₁|/N ≤ r. By Lemma 5(a), k ∈ NP+b if and only if p_{sgn t} = 1. Let ψ⁺ = ψ·1_{(0,∞)} ∈ C_c^∞, ψ⁺_j(t) = 2^{−j}ψ⁺(2^{−j}t). As ψ is odd,

σ_j(NP+b) = Σ_εε₁⋯ε_n p_ε Σ_{k∈ℤⁿ}f_ε(k), f_ε(y) = ∏_iψ⁺_{j_i}(ε_it_i(y−u)).

∫f_ε = |det Ω|(∫₀^∞ψ)ⁿ = |det Ω|. The support of f_ε has volume ≤ C2^{j₁+…+j_n}, and |∇f_ε| ≤ C2^{−j₁−…−j_n}2^{−j_n}. Comparing f_ε(k) with the integral over the unit cube at k we get |Σ_kf_ε(k)−|det Ω|| ≤ C2^{−j_n}. (The neighbourhood of the support has comparable volume, because 2^{j_i} ≥ 1.) So |σ_j(NP+b)| ≥ |Δ||det Ω|−C2^{−j_n} ≥ |det Ω|−C2^{−j_n}.

*Error term.* 1_{NW+b} and 1_{NP+b} differ only on NE+b. For k ∈ NE+b the point t = t(k−u) lies in F_N := {t ∈ ℝⁿ : v+N^{−1}Σt_iω_i ∈ E}. This is a definable family with the parameter N > 0 (b does not occur), and dim F_N = dim E ≤ n−1. The points t(k−u), k ∈ ℤⁿ, form a translate of the lattice Ω^{−1}ℤⁿ; so each unit cube contains at most C of them, uniformly in u. By Lemma 3 with L_i = 2^{j_i+1} at most C2^{j₁+…+j_n−j_n} points k ∈ ℤⁿ∩(NE+b) satisfy |t_i| ≤ 2^{j_i+1} for all i. Each term of σ_j is at most ‖ψ‖_∞ⁿ2^{−j₁−…−j_n}. Hence

|σ_j(NW+b)−σ_j(NP+b)| ≤ C2^{−j_n}.

*End.* Choose j_* so large, depending on W only, that both errors together are ≤ ½|det Ω|. Then |σ_j(A)| ≥ ½|det Ω| for every admissible j, and Lemma 4 gives ‖A‖ ≥ ½c₀(n)·#{admissible j}. With J = log₂(rN)−1 the admissible j are the integer points with J ≥ j₁, j_i ≥ j_{i+1}+κ, j_n ≥ j_*; their number is (1+o(1))(log₂N)ⁿ/n! as N → ∞, where o(1) depends on W only. Since log₂N ≥ ln N, the number is ≥ (ln N)ⁿ/(2·n!) for N ≥ N₀(W). So ‖A‖ ≥ c₀(n)(ln N)ⁿ/(4·n!) for all real N ≥ N₀(W) and all b ∈ ℝⁿ. ∎

## 7. Conclusion

By Lemma 1 and Proposition 2, (α) or (β) holds. In case (α), (N) holds with every constant, in case (β) by Proposition 6 with c₀(n)/(4·n!). So the Theorem is true with c(n) = c₀(n)/(4·n!), where c₀(n) comes from the fixed function ψ of Section 4. Order of the constants in Section 6: P; v, ω, K, r, Δ; κ; then j_*; then N₀.

Remarks. (1) The known result for polyhedra is not needed; Proposition 6 with W = P proves it. (2) No growth condition on the structure enters. The reason is Lemma 3: in a box whose shortest side is 2^{j_n} the lower-dimensional part contains at most the fraction C2^{−j_n} of the lattice points, by uniform finiteness alone, with a constant that is uniform in the scale N. (3) The proof does not decide whether (α) and (β) can hold together; the Theorem does not claim that they exclude each other.

## 8. Second reading of the proof (points that decide the validity)

1. *Uniformity in b.* In Proposition 2 b enters only as a translation of the test function; in Section 6 the family F_N does not contain b, and the number of points of a translated lattice in a unit cube is bounded uniformly in the translation.
2. *Uniformity in N and j.* Lemma 3 is applied to one definable family with the real parameters N and L; its constant depends on W and P only. This is the only place where o-minimality is used in case (β).
3. *The constant c(n).* |det Ω| occurs in the main term and in Lemma 4 and cancels; |Δ| ≥ 1 because Δ is an integer; ψ is fixed. All other constants enter only j_* and N₀.
4. *Case (α).* The factor |sin 4πRξ_n| compensates the weak decay for small ξ_n, so sup|η̂| ≤ CN^{n−3/2} holds for all ξ, also for ξ near 0.
5. *Points of S itself* (whether they belong to W or not) play no role in Proposition 2, because all points of the support of η have distance ≥ R from the surface.

Finished: Tuesday 29 December 2026, 23:15 PT
