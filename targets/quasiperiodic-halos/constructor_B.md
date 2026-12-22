Curated by Paata Ivanisvili

# Nazarov's conjecture for sets whose thin sections are rare (N223; constructor B)

22 December 2026 (Pacific time). **Status: complete proofs by one author, not yet checked by anybody else. Nothing of this file is on the sheet.** The file is self-contained: it uses only the tools of Section 1.

## 0. Results

e(t) = exp(2πit), 𝕋 = ℝ/ℤ, ‖P‖ = ∫_{𝕋^n}|P| for a trigonometric polynomial P on 𝕋^n, ‖S‖ = ‖Σ_{k∈S}e(k·x)‖ for finite S ⊂ ℤ^n. For a bounded W ⊂ ℝ^n the Lebesgue constant is L_N(W) = ‖ℤ^n∩NW‖. *Nazarov's conjecture:* L_N(W) ≥ c(W)(ln N)^n for all large N, if W contains a ball. B(z,r) is the open Euclidean ball. N, λ are real numbers. We say that **W satisfies (N) with the constant c** if

 (N) there is N_0 with ‖ℤ^n∩(NW+b)‖ ≥ c (ln N)^n for all real N ≥ N_0 and **all** b ∈ ℝ^n.

(b = 0: the conjecture for W. The uniformity in b is needed in the proofs of Theorems B, C.)

**Two geometric conditions.** Let G ⊂ V ⊂ ℝ^n.
- (K) *corkscrew condition on G with c, r_0 ∈ (0,1]:* for all x ∈ G and 0 < s ≤ r_0 there is z ∈ ℝ^n with B(z,cs) ⊂ V∩B(x,s).
- (C) *horn condition on G with α, c_0, h_0 ∈ (0,1] and unit vectors ν_1,…,ν_L:* for every x ∈ G there is l with x+{sν_l+w : 0 < s < h_0, |w| < c_0s^{1/α}} ⊂ V. (α = 1: cones.)

> **Theorem A.** Let ∅ ≠ W ⊂ ℝ^n be bounded, n ≥ 1. (i) If (K) holds on G = W (with V = W), then W satisfies (N) with a constant c(n,c). (ii) If (C) holds on G = W, then W satisfies (N) with a constant c(n,α).

Examples (Section 4): (i) bounded John domains, for example the snowflake domain. (ii) Bounded open sets whose boundary is locally the graph of a Hölder function with exponent α, the set lying on one side; α = 1: Lipschitz domains; arbitrary, also infinite, unions of convex sets K_β ⊂ [−A,A]^n that all contain a ball of a fixed radius t; every neighbourhood {x : dist(x,E) < t} of a bounded set E ≠ ∅, for **every** t > 0; sets that are star-shaped with respect to a ball. All of these with α = 1 have the constant c(n). With W, every set between W and its closure has the same property.

**Good exposed points.** Let W ⊂ ℝ^n, q ∈ ℝ^n, 0 < r_1 ≤ 1. We call q a *good exposed point of W with radius r_1* if
 (E) q ∈ cl W, and there is a unit vector ξ with ξ·(x−q) > 0 for all x ≠ q in the closure of W∩B(q,r_1);
 (G) on G = W∩B(q,r_1/2), with V = W, (K) holds with some c and with r_0 = r_1/2, or (C) holds with some α, c_0, ν_l and with h_0 ≤ r_1/4.
This depends only on W∩B(q,r_1). For example, if x_0 ∈ ℝ^n and q is a point of cl W with maximal distance from x_0, then (E) holds; so q is a good exposed point if W is a Lipschitz or Hölder domain *near q*.

> **Theorem B (one good exposed point is enough).** Let W ⊂ ℝ^n be bounded. If W or ℝ^n∖W has a good exposed point, then W satisfies (N), with a constant c(n,c) in the case (K) and c(n,α) in the case (C).

> **Theorem C (stability).** Let W_0 ⊂ ℝ^n be bounded and satisfy (N) with a constant c_0, and let 0 < ε ≤ 1. There is N_1 such that ‖R‖ ≥ c_0(ε/2n)^n(ln N)^n for all N ≥ N_1, b ∈ ℝ^n and every finite R ⊂ ℤ^n that differs from ℤ^n∩(NW_0+b) in at most N^{n−ε} points (added or removed).

> **Corollary G.** Let W ⊂ ℝ^n be bounded, B a ball and W_0 a set such that (WΔW_0)∩B has upper Minkowski dimension < n, and W_0 or ℝ^n∖W_0 has a good exposed point q with radius r_1, B(q,r_1) ⊂ B. Then W satisfies (N).

> **Theorem D (tame sets).** Let W ⊂ ℝ^n be bounded with non-empty interior. (i) If W is a polyhedron, i.e. a finite Boolean combination of half-spaces (not necessarily convex, closed or connected), then W satisfies (N) with a constant c(n). (ii) If W is semialgebraic or subanalytic, or more generally definable in some polynomially bounded o-minimal expansion of the real field, then W satisfies (N). (Bounded subanalytic sets are globally subanalytic.)

> **Theorem E (growth faster than ln N).** Let n ≥ 2, let W ⊂ ℝ^n be bounded with non-empty interior, and suppose that for some primitive ξ ∈ ℤ^n the set cl{ξ·x : x ∈ W} ∖ {ξ·x : x ∈ int W} ⊂ ℝ has measure 0. Then inf_b‖ℤ^n∩(NW+b)‖/ln N → ∞ as N → ∞. This holds for every bounded domain (connected open set) and for every set between a bounded domain and its closure.

> **Theorem F (quasi-periodic halos in every dimension).** Let F: ℝ^n → [0,1] be Hölder continuous with exponent α and compact support, F ≢ 0. Let θ ∈ ℝ^n satisfy dist(lθ,ℤ^n) ≥ c_0l^{−s} for all integers l ≥ 1, with c_0 > 0, s ≥ 1. Then R_N = {k ∈ ℤ^n : {k·θ} < F(k/N)} satisfies ‖R_N‖ ≥ c(n,α,s)(ln N)^n for all real N ≥ N_0(F,θ).

All these results have the same source, the criterion of Section 2. Logical order: Section 1 → Theorem 1 → Lemma 2 → A, B; C is independent of the rest; A, C → D(i); Theorem 1, C → D(ii); E uses only (1.1); F uses Theorem 1 and (1.2).

## 1. Tools

**(1.0) McGehee–Pigno–Smith.** There is an absolute constant C_0 ∈ (0,1] with ∫_0^1|Σ_{j=1}^Ja_je(k_jt)|dt ≥ C_0Σ_{j=1}^J|a_j|/j for all integers k_1 < … < k_J and complex a_j.

**(1.1) Tree inequality** (iteration of B. Hanson's fibre inequality, arXiv:2003.01561, Theorem 1.2). Let P(x) = Σ_{m∈S}a_me(m·x), S ⊂ ℤ^n finite and non-empty, a_m ≠ 0 for m ∈ S. For m ∈ ℤ^n (or ℝ^n) and i ≤ n let m^{(i)} = (m_1,…,m_i). A *node of level i* is an element κ = m^{(i)}, m ∈ S; ∅ is the only node of level 0. The *children* of a node κ of level i < n are the integers t for which (κ,t) is a node; R(κ) ≥ 1 is their number. For a node κ of level i and j ≤ i let r_j(κ) be the position of κ_j in the increasing list of the children of κ^{(j−1)}, and w(κ) = Π_{j≤i}1/r_j(κ), w(∅) = 1. Then
 ‖P‖ ≥ C_0^n Σ_{m∈S}|a_m|w(m).
*Proof.* For a node κ of level i let P_κ(x_{i+1},…,x_n) = Σa_{(κ,m')}e(m'·(x_{i+1},…,x_n)), the sum over (κ,m') ∈ S; for i = n, P_κ = a_κ. If t_1 < … < t_R are the children of κ, then P_κ = Σ_je(t_jx_{i+1})P_{(κ,t_j)}. Apply (1.0) in x_{i+1} for fixed (x_{i+2},…,x_n) and integrate: ‖P_κ‖ ≥ C_0Σ_j‖P_{(κ,t_j)}‖/j. Start with κ = ∅ and iterate. ∎

**(1.2) Sublattices.** Let A be an integer n×n matrix, det A ≠ 0, x_0 ∈ ℤ^n, and (a_k) finitely supported on ℤ^n. Then ‖Σ_ka_ke(k·x)‖ ≥ ‖Σ_{m∈ℤ^n}a_{x_0+Am}e(m·x)‖.
*Proof.* Let f be the left polynomial, Γ = Aℤ^n, D = |det A|, Γ* = {η ∈ ℝ^n : η·k ∈ ℤ for k ∈ Γ}. By orthogonality of the characters of ℤ^n/Γ, f_1 := Σ_{k∈x_0+Γ}a_ke(k·x) = D^{−1}Σ_{η∈Γ*/ℤ^n}e(−x_0·η)f(x+η), so ‖f_1‖ ≤ ‖f‖. And f_1(x) = e(x_0·x)g(A^Tx), where g is the right polynomial; x ↦ A^Tx is a surjective endomorphism of 𝕋^n and preserves the Haar measure. ∎

**(1.3) Windows.** For r > 0 let φ(v) = |B(0,r/2)∩(v+B(0,r/2))|/|B(0,r/2)|, v ∈ ℝ^n. Then φ is continuous, 0 ≤ φ ≤ 1, φ > 0 exactly on B(0,r), and φ ≥ (3/4)^n on B(0,r/4), because there the intersection contains the ball about v/2 of radius 3r/8. Moreover φ(v) = ∫φ̂(η)e(η·v)dη with φ̂ = (1̂_{B(0,r/2)})²/|B(0,r/2)| ≥ 0 and ∫φ̂ = φ(0) = 1. For N > 0, b ∈ ℝ^n and finitely supported (a_k):
 (a) ‖Σ_kφ((k−b)/N)a_ke(k·x)‖ ≤ ‖Σ_ka_ke(k·x)‖; (b) ‖Σ_{k∈ℤ^n}φ((k−b)/N)e(k·x)‖ ≤ 1.
*Proof.* (a) With f = Σa_ke(k·x) the left polynomial is ∫φ̂(η)e(−η·b/N)f(x+η/N)dη. (b) Apply (a) to the Fejér kernels of 𝕋^n, whose norm is 1 and whose coefficients tend to 1; the left side has a fixed finite set of frequencies. ∎

## 2. The criterion

**Setting.** V ⊂ ℝ^n is bounded, λ ≥ 1, b ∈ ℝ^n. For κ ∈ ℤ^i, 1 ≤ i ≤ n, let p_κ = (κ−b^{(i)})/λ ∈ ℝ^i. P = Σ_ma_me(m·x) is a trigonometric polynomial, and τ ∈ ℝ, H ∈ (0,∞], ϑ ∈ (0,1] are such that
 (2.1) if a_m ≠ 0, then p_m ∈ V and the first coordinate of p_m is ≥ τ;
 (2.2) if p_m ∈ V and the first coordinate of p_m is < τ+H, then |a_m| ≥ ϑ.
κ ∈ ℤ^i, i ≥ 1, is *low* if the first coordinate of p_κ is < τ+H, and *occupied* if there is m ∈ ℤ^n with m^{(i)} = κ and p_m ∈ V. By (2.1), (2.2) the low nodes of P are exactly the low occupied κ. (Main case: V = W, a_m = 1 for p_m ∈ W, a_m = 0 otherwise, H = ∞; then all κ are low and P is the exponential sum of ℤ^n∩(λW+b). In this case τ is any number below all first coordinates.)
For 1 ≤ i ≤ n−1 and y ∈ ℝ^i let V_y = {x ∈ ℝ^{n−i} : (y,x) ∈ V}, and let ρ_i(y) = ρ_i(V;y) be the supremum of the radii of the balls of ℝ^{n−i} contained in V_y (0 if there are none).

**Theorem 1.** *Let γ ∈ (0,1], C ≥ 1, r ∈ (0,1]. Suppose, in this setting,*
 (T) *for 1 ≤ i ≤ n−1 and λ^{−1/2} ≤ δ ≤ 1 there are at most Cλ^iδ^γ low occupied κ ∈ ℤ^i with ρ_i(p_κ) < δ;*
 (2.3) *{y ∈ V : τ ≤ y_1 < τ+H} contains a ball of radius r.*
*Then ‖P‖ ≥ c(n,γ)ϑ(ln λ)^n for λ ≥ λ_0(n,γ,C,r), where c(n,γ) = C_0^nΠ_{i=1}^n(σ_i/8), σ_i = (γ/8)^{n−i}.*

*Proof.* "λ large" means λ ≥ λ_0(n,γ,C,r). A low node κ of level i, 1 ≤ i < n, is *poor* if R(κ) < λ^{1−σ_{i+1}/2}.

*(a) Few low nodes are poor.* Let δ_i = √n·λ^{−σ_{i+1}/2}; then λ^{−1/2} ≤ δ_i ≤ 1 for λ large. Let κ be a low node of level i with ρ_i(p_κ) ≥ δ_i. Then V_{p_κ} contains a ball of ℝ^{n−i} of radius ¾δ_i, hence λV_{p_κ}+(b_{i+1},…,b_n) contains a cube with edges parallel to the axes and of length ≥ 2·¾δ_iλ/√n = (3/2)λ^{1−σ_{i+1}/2} ≥ 1. So at least (3/2)λ^{1−σ_{i+1}/2}−1 ≥ λ^{1−σ_{i+1}/2} integers t (λ large) are first coordinates of lattice points of this cube; they are children of κ, and κ is not poor. By (T) there are at most Cλ^iδ_i^γ ≤ Cn λ^{i−γσ_{i+1}/2} poor low nodes of level i.

*(b) The root.* By (2.3) the root has J ≥ 2rλ/√n−1 ≥ λ^{1−σ_1/2} low children (λ large). By (2.1) and the definition of "low" they stand before all other children. So their positions are 1,…,J.

*(c) Induction.* Let T_0* = {∅}, and for 1 ≤ i ≤ n let T_i* be the set of the low nodes κ of level i with r_j(κ) ≥ λ^{1−σ_j} for 1 ≤ j ≤ i. Let M_i = Σ_{κ∈T_i*}w(κ), so M_0 = 1, and c_i' = Π_{j≤i}σ_j/8. We show M_i ≥ c_i'(ln λ)^i. If ν ≥ λ^{1−σ/2} is an integer and 0 < σ ≤ 1, then
 Σ_{λ^{1−σ}≤j≤ν}1/j ≥ ln((ν+1)/(λ^{1−σ}+1)) ≥ ln(λ^{σ/2}/2) ≥ (σ/4)ln λ (λ large).
With (b) this gives M_1 ≥ (σ_1/4)ln λ. Let 1 ≤ i < n. All children of a low node lead to low nodes. So M_{i+1} is the sum of w(κ)Σ1/j over κ ∈ T_i*, where j runs over the integers in [λ^{1−σ_{i+1}},R(κ)]; and M_{i+1} ≥ (σ_{i+1}/4)ln λ·Σw(κ) over the κ ∈ T_i* that are not poor. If κ ∈ T_i*, then w(κ) ≤ λ^{−i+σ_1+…+σ_i}, and σ_1+…+σ_i ≤ σ_{i+1}Σ_{j≥1}(γ/8)^j ≤ γσ_{i+1}/7. So by (a) the poor κ ∈ T_i* have together the weight at most Cnλ^{−γσ_{i+1}/2+γσ_{i+1}/7} ≤ ½c_i'(ln λ)^i ≤ ½M_i (λ large). Hence M_{i+1} ≥ (σ_{i+1}/8)ln λ·M_i.

*(d)* The elements of T_n* are low m with a_m ≠ 0, so |a_m| ≥ ϑ. By (1.1), ‖P‖ ≥ C_0^nϑM_n ≥ C_0^nϑc_n'(ln λ)^n. ∎

*Remark.* (T) is used only for the n−1 values δ = δ_i. Poor nodes may stand first in the order of the children: only their number and the bound w(κ) ≤ λ^{−i+σ_1+…+σ_i} are used.

## 3. Thin sections are rare

**Lemma 2.** *Let G ⊂ V ⊂ [−A,A]^n, A ≥ 1, n ≥ 2, 1 ≤ i ≤ n−1, λ ≥ 1, b' ∈ ℝ^i, 1/λ ≤ δ ≤ 1. Let Z be the set of the points y ∈ λ^{−1}(ℤ^i−b') with ρ_i(V;y) < δ for which there is x ∈ ℝ^{n−i} with (y,x) ∈ G.*
*(i) If (K) holds on G with c, r_0, then |Z| ≤ C_1λ^iδ^γ, where γ = γ(n,c) ∈ (0,1) depends only on n and c, and C_1 on n, c, r_0, A.*
*(ii) If (C) holds on G with α, c_0, h_0, ν_1,…,ν_L, then |Z| ≤ C_2λ^iδ^α, where C_2 depends on n, α, c_0, h_0, L, A.*

*Proof.* The number of points of λ^{−1}(ℤ^i−b') in a box of ℝ^i in arbitrary position with edges s_1,…,s_i ≥ 1/λ is at most (1+2√i)^iλ^iΠs_j: the cubes y+[0,1/λ)^i are disjoint and lie in the concentric parallel box with edges s_j+2√i/λ. We call this (3.0). In particular |Z| ≤ C(A)λ^i, and we may assume that δ is smaller than a constant that depends on the data.

**(i)** Put δ_0 = 2δ/c. We may assume δ_0 ≤ r_0.
*(P) If y ∈ Z and δ_0 ≤ s ≤ r_0, then the ball B(y,s) ⊂ ℝ^i contains a ball of radius cs/2 that is disjoint from Z.* Take x with (y,x) ∈ G, and z = (z',z'') ∈ ℝ^i×ℝ^{n−i} with B(z,cs) ⊂ V∩B((y,x),s). If |y'−z'| < cs/2, then V_{y'} contains the ball about z'' of radius (√3/2)cs > cs/2 ≥ δ, so y' ∉ Z. And |z'−y| ≤ |z−(y,x)| ≤ s−cs, so B(z',cs/2) ⊂ B(y,s).
*Covering.* Let m be the least integer ≥ 8√i/c. *Claim:* let Q be a half-open cube of edge ℓ with δ_0 ≤ ℓ/4 ≤ r_0, divided into m^i half-open cubes of edge ℓ/m. Then at least one of them is disjoint from Z. Let Q' be the concentric cube of edge ℓ/2. If Z∩Q' = ∅, one of the small cubes lies in Q', because m ≥ 8. Otherwise take y ∈ Z∩Q' and s = ℓ/4 in (P): B(y,ℓ/4) ⊂ Q contains a ball B(z',cℓ/8) that is disjoint from Z. The small cube that contains z' has diameter √iℓ/m ≤ cℓ/8 and is half-open; so it lies in this ball.
Cover [−A,A]^i by at most C(A,r_0) half-open cubes of edge 4r_0. Divide each of them, drop the small cubes that are disjoint from Z, and repeat. After k steps Z is covered by C(A,r_0)(m^i−1)^k cubes of edge 4r_0m^{−k}, as long as r_0m^{−(k−1)} ≥ δ_0. Take the largest such k. Then k ≥ 1, 4r_0m^{−k} < 4δ_0 and m^k ≤ mr_0/δ_0. Define γ_i ∈ (0,1) by m^i−1 = m^{i−γ_i}. The number of cubes is ≤ C(m^k)^{i−γ_i} ≤ C'δ^{−(i−γ_i)}. By (3.0) each of them contains at most C''(λδ)^i points of Z. So |Z| ≤ C_1λ^iδ^{γ_i}. Take γ = min_{1≤i<n}γ_i.

**(ii)** Write ν_l = (a_l,b_l) ∈ ℝ^i×ℝ^{n−i}. Let (y,x) ∈ G and let l be the index of this point in (C). If 0 < s < h_0, v ∈ ℝ^i and |v| ≤ c_0s^{1/α}/2, then V_{y+sa_l+v} contains the ball about x+sb_l of radius (√3/2)c_0s^{1/α}. Hence
 (Q) ρ_i(y+sa_l+v) > c_0s^{1/α}/2 for 0 < s < h_0, |v| ≤ c_0s^{1/α}/2.
*a_l is not small.* Let δ_1 = c_0(h_0/2)^{1/α}/2; we may assume δ ≤ δ_1. If y ∈ Z, then |a_l| ≥ β_0 := c_0(h_0/2)^{1/α−1}/2. Otherwise (Q) with s = h_0/2 and v = −sa_l, |v| < sβ_0 = c_0s^{1/α}/2, gives ρ_i(y) > δ_1 ≥ δ.
*Tubes.* Fix l and let Z_l be the set of the y ∈ Z that have a point (y,x) ∈ G with index l. Suppose that Z_l ≠ ∅, so |a_l| ≥ β_0. Divide the space a_l^⊥ ⊂ ℝ^i into half-open cubes of edge δ/√i (nothing to do if i = 1); this divides ℝ^i into tubes parallel to a_l. At most C(A/δ)^{i−1} tubes meet [−A,A]^i. For y ∈ ℝ^i let s(y) = y·a_l/|a_l|². Let y, y_1 ∈ Z_l lie in the same tube, and s := s(y_1)−s(y) ∈ [0,h_0). Then y_1 = y+sa_l+v with v ⊥ a_l, |v| < δ. If c_0s^{1/α}/2 ≥ δ, then (Q) would give ρ_i(y_1) > δ. So s < s_* := (2δ/c_0)^α. Therefore in a part of the tube on which s(·) varies in an interval of length h_0/2 all points of Z_l lie in a box with i−1 edges δ and one edge s_*|a_l| ≤ s_*. As s_* ≥ min(1,2δ) ≥ 1/λ, (3.0) gives at most Cλ^iδ^{i−1}s_* points. On [−A,A]^i, |s(·)| ≤ A√i/β_0, so C(A,β_0,h_0) parts suffice for each tube. Altogether |Z_l| ≤ C(A/δ)^{i−1}·C·λ^iδ^{i−1}s_* ≤ C'λ^iδ^α. Sum over l ≤ L. ∎

## 4. Proof of Theorem A; examples

*Proof of Theorem A.* Let W ⊂ [−A,A]^n, A ≥ 1. Use Theorem 1 with V = W, λ = N, a_m = 1 if p_m ∈ W and a_m = 0 otherwise, ϑ = 1, H = ∞. Then P is the exponential sum of ℤ^n∩(NW+b). (T) holds by Lemma 2 with G = W, b' = b^{(i)}: a low occupied κ gives a point p_κ ∈ λ^{−1}(ℤ^i−b^{(i)}) over which W has a point; the constants do not depend on b, and δ ≥ N^{−1/2} ≥ 1/N. (2.3) holds with r = cr_0, respectively with r = c_0(h_0/2)^{1/α}. The exponent γ is γ(n,c), respectively α, and Theorem 1 gives the constant c(n,γ). ∎

*N_0 depends only on the data in the condition (n, c, r_0, A, or n, α, c_0, h_0, L, A). In the proof (K) is used only for s ≥ δ_0 ≥ N^{−1/2}. So the theorem holds at a single scale N, for sets W that depend on N and satisfy (K) for N^{−1/2} ≤ s ≤ r_0.*

**Examples.**
1. *John domains satisfy (K).* W is bounded and open, x_0 ∈ W, c_J ∈ (0,1], and every x ∈ W can be joined to x_0 in W by a curve g parametrized by arc length, g(0) = x, with dist(g(t),W^c) ≥ c_Jt. Let ϱ = dist(x_0,W^c) and 0 < s ≤ r_0 = min(1,2ϱ). If the length of g is ≥ s/2, take z = g(s/2): B(z,c_Js/2) ⊂ W∩B(x,s). Otherwise |x−x_0| < s/2, and B(x_0,s/2) ⊂ W∩B(x,s). So c = c_J/2.
2. *Unions of convex sets satisfy (C) with α = 1.* Let W = ∪K_β ⊂ [−A,A]^n, K_β convex, K_β ⊃ B(z_β,t), t ≤ 1; D = 2A√n. Let ν_1,…,ν_L be a (t/2D)-net of the unit sphere, c_0 = t/2D, h_0 = t/4. Let x ∈ K = K_β, z_0 = z_β, 0 < s < h_0, |w| < c_0s. If |x−z_0| ≥ t/2, let ν = (z_0−x)/|z_0−x| and |ν_l−ν| ≤ t/2D. Then x+sν_l+w = x+sν+w', |w'| < st/D ≤ st/|z_0−x|; with ϑ = s/|z_0−x| < 1 this is (1−ϑ)x+ϑ(z_0+w'/ϑ), |w'/ϑ| < t, a point of K. If |x−z_0| < t/2, then |x+sν_l+w−z_0| < t/2+2s < t for every l.
 *Special cases:* {dist(·,E) < t} = ∪_{e∈E}B(e,t); a set that is star-shaped with respect to every point of B(z_0,t) is the union of the convex hulls of {x}∪B(z_0,t), x ∈ W; finite unions of convex sets with interior points.
3. *Hölder boundary.* Let W be bounded and open, and suppose that every q ∈ ∂W has a ball B(q,2ϱ_q), orthonormal coordinates and a function g with |g(x')−g(z')| ≤ M|x'−z'|^α such that in B(q,2ϱ_q) the set W is {x_n > g(x')}. Then (C) holds with this α. Indeed, finitely many balls B(q_l,ϱ_l) cover ∂W; let ν_l be the direction of the x_n-axis in the l-th coordinates, M ≥ 1 the largest constant, and let the points of W outside these balls have distance ≥ η from W^c. Let c_0 = (2M)^{−1/α} ≤ ½ and h_0 ≤ ½min(1,η,ϱ_1,ϱ_2,…). For x ∈ W∩B(q_l,ϱ_l), 0 < s < h_0, |w| < c_0s^{1/α} the point x+sν_l+w lies in B(q_l,2ϱ_l), and x_n+s+w_n > g(x')+s/2 ≥ g(x')+M|w'|^α ≥ g(x'+w'), because |w_n| < c_0s^{1/α} ≤ s/2 and M|w'|^α ≤ Mc_0^αs = s/2. For the other x ∈ W any l will do.
4. *Between W and its closure.* If (K) or (C) holds on W and W ⊂ W' ⊂ cl W, then it holds for W', with c/2 instead of c, respectively with the same constants. For (K) take x_1 ∈ W with |x−x_1| < s/2 and s/2 instead of s. For (C) let x_j → x, x_j ∈ W, with the same index l; then x+sν_l+w = x_j+sν_l+(w+x−x_j) ∈ W for large j.

*Lattice form.* Let R ⊂ ℤ^n∩[−AN,AN]^n be non-empty and suppose that for every k ∈ R and N^{1/2} ≤ s ≤ r_0N there is z with B(z,cs) ⊂ B(k,s) and ℤ^n∩B(z,cs) ⊂ R. Then ‖R‖ ≥ c'(n,c)(ln N)^n for N ≥ N_0(n,c,r_0,A). (Apply the single-scale form to W = N^{−1}(R+[−½,½)^n): ℤ^n∩NW = R, and for N large W satisfies (K) with c/4 for 2N^{−1/2} ≤ s ≤ r_0; this is enough, since the proof uses (K) only for s ≥ 2δ/(c/4) ≥ 8N^{−1/2}/c.) So the lattice statement (i) of the sheet holds, in every dimension, for all R with this property, with a constant that depends on n and c. By the proof of Theorem C the same is true for every R' that differs from such an R in at most N^{n−ε} points, if the property of R holds for N^{1−ε/n} ≤ s ≤ r_0N; the constant then depends on n, c, ε.

## 5. Proof of Theorem B: one good exposed point

Let q be a good exposed point of W with radius r_1. Replace W by W−q and b by b+Nq; so q = 0. Let n ≥ 1, G_0 = W∩B(0,r_1), and let ξ be as in (E).

*(1) A cap.* On the compact set cl G_0∖B(0,r_1/4) the function ξ·x is positive, so it is ≥ h there for some h ∈ (0,1]. Hence
 (5.1) ξ·x ≥ 0 on G_0, and x ∈ G_0, ξ·x < h imply |x| < r_1/4. Moreover inf_{G_0}ξ·x = 0, because 0 ∈ cl W.

*(2) A sublattice.* Let ω_1 = ξ, ω_2, …, ω_n be an orthonormal basis of ℝ^n and O the matrix with columns ω_i. Let L = λ = N^{1/2}. Let w_i ∈ ℤ^n with |w_i−Lω_i| ≤ √n, and A = (w_1|…|w_n) = L(O+E), so ‖E‖ ≤ n/L (operator norm). For L ≥ 2n the matrix O+E is invertible, and T := (O+E)^{−1} satisfies ‖T‖ ≤ 2, ‖T^{−1}‖ ≤ 2 and T−O^{−1} = −TEO^{−1}, so ‖T−O^{−1}‖ ≤ 2n/L. Since (O^{−1}x)_1 = ξ·x,
 (5.2) |(Tx)_1−ξ·x| ≤ 2n/L for |x| ≤ 1.

*(3) Window and restriction.* Let φ be the window (1.3) with r = r_1. Let R = ℤ^n∩(NW+b). By (1.3)(a) and (1.2) with x_0 = 0, ‖R‖ ≥ ‖P‖ with
 P(x) = Σ_{m∈ℤ^n}a_me(m·x), a_m = φ((Am−b)/N) if (Am−b)/N ∈ W, a_m = 0 otherwise.
Put b_1 = A^{−1}b and p_m = (m−b_1)/λ. Then (Am−b)/N = (L/N)(O+E)(m−b_1) = T^{−1}p_m. So a_m ≠ 0 if and only if p_m ∈ V := T(G_0).

*(4) Theorem 1 applies to P, V, λ, b_1.* Let τ = inf{y_1 : y ∈ V} and H = h/2. By (5.1) and (5.2), |τ| ≤ 2n/L. If y = Tx ∈ V, x ∈ G_0, and y_1 < τ+h/2, then ξ·x < h/2+4n/L ≤ 3h/4 for N large, so |x| < r_1/4 by (5.1). Hence (2.1) and (2.2) hold with ϑ = (3/4)^n. V ⊂ [−2,2]^n. Let G = {y ∈ V : y_1 < τ+h/2}.
 *(T).* We check (K) or (C) on G, with respect to V; then Lemma 2 gives (T), because a low occupied κ has a point of G over p_κ.
 Case (K). Let y = Tx ∈ G and 0 < s ≤ r_1. As |x| < r_1/4 and s/2 ≤ r_1/2, there is a ball B(z,cs/2) ⊂ W∩B(x,s/2) ⊂ G_0. Its image under T contains B(Tz,cs/4), because ‖T^{−1}‖ ≤ 2, and lies in V∩B(y,s), because ‖T‖ ≤ 2. So (K) holds on G with c/4 and r_0 = r_1.
 Case (C). Let y = Tx ∈ G, let l be the index of x, 0 < s' < h_0/2, μ_l = |Tν_l| ∈ [½,2], ν_l' = Tν_l/μ_l and s = s'/μ_l ∈ [s'/2,2s'], so s < h_0. All points x+sν_l+w with |w| < c_0s^{1/α} lie in W, and in B(0,r_1), since r_1/4+2s < r_1/4+2h_0 ≤ 3r_1/4. Their images y+s'ν_l'+Tw lie in V. The vectors Tw fill the ball of radius c_0s^{1/α}/2 ≥ c_0's'^{1/α} with c_0' = c_02^{−1−1/α}. So (C) holds on G with α, c_0', h_0/2 and the directions ν_l'.
 The constants in Lemma 2 do not depend on N and b. The exponent is γ(n,c/4), respectively α.
 *(2.3).* Choose y ∈ V with y_1 < τ+h/8. In case (K) use s = min(r_1,h/8): V∩B(y,s) contains a ball of radius cs/4, and its points have first coordinates in [τ,τ+h/4). In case (C) use s' = ½min(h_0/2,h/8): the points y+s'ν_l'+w', |w'| < c_0's'^{1/α}, lie in V and have first coordinates < τ+h/8+2s' ≤ τ+h/4. So r in (2.3) depends only on n, c, h, r_1, respectively n, α, c_0, h_0, h.
Theorem 1 gives ‖R‖ ≥ ‖P‖ ≥ c(n,γ)(3/4)^n(ln λ)^n = c(n,γ)(3/8)^n(ln N)^n for N ≥ N_0, for all b. This proves Theorem B for a good exposed point of W.

*(5) The complement.* Let ℝ^n∖W have the good exposed point 0. Let a'_k = φ((k−b)/N) for k ∈ ℤ^n∖R, and a'_k = 0 for k ∈ R. By (1.3)(b), then (a), ‖Σ_ka'_ke(k·x)‖ ≤ 1+‖Σ_{k∈R}φ((k−b)/N)e(k·x)‖ ≤ 1+‖R‖. For k = Am we have k ∉ R if and only if (Am−b)/N ∈ ℝ^n∖W. So steps (1)–(4) for ℝ^n∖W and the coefficients a'_{Am} give 1+‖R‖ ≥ c(n,γ)(3/8)^n(ln N)^n. (In (1)–(4) the boundedness of W was not used, only the finiteness of the set of the m with a_m ≠ 0.) ∎

*Remarks.* (1) N_0 depends only on n, r_1, h and the constants in (G). By scaling (r_1^{−1}W, r_1N instead of W, N) the window may shrink with N: if for a given N the hypotheses hold with a radius r_1(N) ≥ N^{−1+ε}, with h(N) ≥ c_1r_1(N) and with (K) for the relevant s, then ‖R‖ ≥ c(ln(r_1(N)N))^n ≥ cε^n(ln N)^n for N large. (2) (E) can be replaced by (5.1). (3) A flat or smooth boundary point is not enough for this method: it has to be exposed. At a point where all principal curvatures of ∂W are ≠ 0 the growth is N^{(n−1)/2} (Liflyand, Ramm, Zaslavsky).

## 6. Stability; proof of Theorem C, Corollary G and Theorem D(i)

*Proof of Theorem C.* Let ‖ℤ^n∩(λW_0+b)‖ ≥ c_0(ln λ)^n for all λ ≥ λ_0 ≥ 1 and all b. Let Q = ⌊N^{1−ε/n}⌋+1. Then Q^n > N^{n−ε}, so one of the Q^n classes x_0+Qℤ^n contains none of the points in which R and ℤ^n∩(NW_0+b) differ. By (1.2) with A = Q·I,
 ‖R‖ ≥ ‖{m ∈ ℤ^n : x_0+Qm ∈ R}‖ = ‖{m ∈ ℤ^n : x_0+Qm ∈ NW_0+b}‖ = ‖ℤ^n∩((N/Q)W_0+(b−x_0)/Q)‖ ≥ c_0(ln(N/Q))^n,
if N/Q ≥ λ_0. As Q ≤ 2N^{1−ε/n}, N/Q ≥ ½N^{ε/n} ≥ N^{ε/2n} for N ≥ 4^{n/ε}. So the claim holds as soon as also N^{ε/2n} ≥ λ_0. ∎
(The same proof with N^{n}/M^n instead of N^{n−ε} changed points, 1 ≤ M ≤ N, gives ‖R‖ ≥ c_0(ln(M/2))^n if M ≥ 2λ_0.)

*Proof of Corollary G.* Let B_1 = B(q,r_1) and W_1 = (W_0∩B_1)∪(W∖B_1). Being a good exposed point with radius r_1 depends only on the set inside B_1. So q is a good exposed point of W_1 or of ℝ^n∖W_1, and W_1 satisfies (N) by Theorem B. The set D = WΔW_1 = (WΔW_0)∩B_1 has upper Minkowski dimension < n−2ε for some ε > 0, so it is covered by CN^{n−2ε} cubes of edge 1/N, and ND+b contains at most 2^nCN^{n−2ε} ≤ N^{n−ε} lattice points for N large. Theorem C with W_0 replaced by W_1 gives the claim. ∎

*Proof of Theorem D(i).* Let H_1,…,H_M be the hyperplanes that bound the half-spaces. The components of ℝ^n∖∪H_j are open convex sets; each of them lies in W or in its complement. Let W' be the union of those that lie in W. As W has interior points, W' ≠ ∅; W' is bounded, and by Example 2 and Theorem A(ii) it satisfies (N) with a constant c(n). The points of ℤ^n in (NW+b)∖(NW'+b) lie on M hyperplanes and in a cube of edge CN+1. A hyperplane {v·x = β} with v_j ≠ 0 contains at most (CN+2)^{n−1} points of ℤ^n in such a cube, since the other coordinates determine x_j. So R = ℤ^n∩(NW+b) and ℤ^n∩(NW'+b) differ in at most C'N^{n−1} ≤ N^{n−1/2} points, and Theorem C with ε = ½ gives (N) for W with the constant c(n)(4n)^{−n}. ∎

## 7. Proof of Theorem D(ii): tame sets

Fix a polynomially bounded o-minimal expansion of the real field; "definable" refers to it (with parameters). Semialgebraic sets and bounded subanalytic sets are definable in such structures (ℝ with its field structure; ℝ_an, see van den Dries–Miller, Duke Math. J. 84 (1996), 497–540). We use: cell decomposition and dimension; dim(cl S∖int S) < d for definable S ⊂ ℝ^d; definable functions of one variable are piecewise constant or strictly monotone and continuous; in a definable family the number of connected components is bounded, and so is the cardinality of the finite members.

**Lemma 3.** *Let (S_t) be a definable family of subsets of [0,1]^d with dim S_t ≤ d−1 for all t. There is C such that for all t and all integers m ≥ 1 at most Cm^{d−1} of the closed cubes of the grid of mesh 1/m in [0,1]^d meet S_t. Consequently |{y ∈ ℝ^d : dist(y,S_t) ≤ r}| ≤ C'r for all t and 0 < r ≤ 1. The same holds for definable families of subsets of a fixed cube [−A,A]^d.*

*Proof.* Induction on d. For d = 1 the sets S_t are finite with bounded cardinality. Let d ≥ 2 and let Q be a grid cube that meets S_t. If S_t∩∂Q = ∅, then S_t∩Q is open and closed in S_t, so the interior of Q contains a component of S_t. For different Q these components are different; their number is bounded. If S_t∩∂Q ≠ ∅, then a face of Q meets S_t. It is a grid cube of dimension d−1 in one of the d(m+1) hyperplanes {x_j = l/m}. The sets S_{t,j,u} = S_t∩{x_j = u} with dim S_{t,j,u} ≤ d−2 form definable families of subsets of [0,1]^{d−1}; by induction each hyperplane of this kind contains at most C_1m^{d−2} faces that meet S_t. For fixed t, j the set of the u with dim S_{t,j,u} = d−1 is definable, and it is finite, since otherwise dim S_t = d. So it has at most K elements, K independent of t. These hyperplanes contain at most dKm^{d−1} faces. A face belongs to at most two cubes. This proves the first claim. For the second take m = ⌊1/r⌋, so r ≤ 1/m ≤ 2r: a point at distance ≤ r from S_t lies in a cube that meets S_t or in one of its 3^d−1 neighbours. ∎

*Proof of Theorem D(ii).* Let U = int W ≠ ∅.
*Step 1: U satisfies (N).* Fix 1 ≤ i ≤ n−1. Let Y = {y ∈ ℝ^i : U_y ≠ ∅} and ρ(y) = ρ_i(U;y). As U is open, U_y is open, and ρ > 0 on Y. ρ is definable. For 0 < δ ≤ 1 let Z_δ = {y ∈ Y : ρ(y) < δ}. This is a definable family of bounded sets; Z_δ ⊂ Z_{δ'} for δ < δ', and ∩_δZ_δ = ∅. Let e(δ) be the supremum of the radii of the closed balls contained in Z_δ (0 if there are none).
 *e(δ) → 0 as δ → 0.* Otherwise there are r > 0, δ_j ↓ 0 and closed balls of radius r and centres z_j in Z_{δ_j}. Pass to a subsequence with z_j → z. The closed ball of radius r/2 about z lies in Z_{δ_j} for all large j, so in Z_δ for every δ > 0. This contradicts ∩Z_δ = ∅.
 *e(δ) ≤ C_1δ^{γ_0} with some γ_0 ∈ (0,1].* e is definable. Near 0 it is 0 or strictly increasing and continuous. In the second case its inverse g is defined on some (0,η), and s ↦ 1/g(1/s) is definable for large s; so it is ≤ s^m for some m ≥ 1 and all large s. This means g(u) ≥ u^m for small u, and so e(δ) ≤ δ^{1/m} for small δ. For the other δ ∈ (0,1] enlarge C_1.
 *Counting.* If y ∈ Z_δ, then dist(y,∂Z_δ) ≤ e(δ): a closed ball about y that does not meet ∂Z_δ is contained in Z_δ. The family ∂Z_δ, 0 < δ ≤ 1, is definable and dim ∂Z_δ ≤ i−1. Let κ ∈ ℤ^i be occupied (for V = U and the scale N) and ρ(p_κ) < δ. Then p_κ ∈ Z_δ, and the cube p_κ+[0,1/N)^i lies within the distance e(δ)+√i/N of ∂Z_δ. These cubes are disjoint. By Lemma 3 the number of these κ is at most N^i·C(e(δ)+√i/N) ≤ C_2N^iδ^{γ_0} for 1/N ≤ δ ≤ 1. (If e(δ)+√i/N > 1, the bound is trivial with a larger constant, because Y is bounded.) C_2 does not depend on N and b.
 So (T) holds for U, with γ the smallest of the γ_0 for i = 1,…,n−1. (2.3) holds because U is open and non-empty. Theorem 1 (main case) gives (N) for U.
*Step 2: W.* W∖U has no interior points, so dim(W∖U) ≤ n−1. By Lemma 3, |{x : dist(x,W∖U) ≤ √n/N}| ≤ C/N, so at most C'N^{n−1} points of ℤ^n lie in N(W∖U)+b. By Theorem C with W_0 = U and ε = ½, W satisfies (N). ∎

*Consequence.* If F ≥ 0 is continuous with compact support and semialgebraic or subanalytic, then **every** set {F > u}, 0 ≤ u < max F, and every set {F ≥ u}, 0 < u < max F, satisfies (N). In structures that define the exponential function (T) can fail: for the cusp {|x_2| < e^{−1/x_1}, 0 < x_1 < 1} the first case of (T) has ≍ N/ln(1/δ) thin sections.

## 8. Proof of Theorem E

There is an integer matrix with determinant 1 and first row ξ; it changes neither norms nor the hypothesis on W. So let ξ = e_1. Let π(x) = x_1, Y = π(int W) (open, non-empty), K_0 = cl π(W)∖Y, a compact null set. For t ∈ Y let ρ(t) > 0 be the supremum of the radii of the balls of ℝ^{n−1} contained in (int W)_t = {x : (t,x) ∈ int W}. ρ is lower semicontinuous on Y: a compact ball in the open set int W may be moved a little in the direction e_1. For δ > 0 let K_δ = K_0∪{t ∈ Y : ρ(t) ≤ δ}.
*K_δ is compact.* Let t_j ∈ K_δ, t_j → t. Then t ∈ cl π(W). If t ∉ Y, then t ∈ K_0. If t ∈ Y, then t_j ∈ Y for large j, so ρ(t_j) ≤ δ and ρ(t) ≤ δ.
As ∩_{δ>0}K_δ = K_0, |K_δ| → 0 for δ → 0. Let 0 < η < |Y|/8, choose δ with |K_δ| < η, and cover K_δ by finitely many open intervals I_1,…,I_g of total length < η.
Let R = ℤ^n∩(NW+b), and use (1.1). A node of level 1 is an integer κ with t = (κ−b_1)/N ∈ π(W) ⊂ Y∪K_0. Either t ∈ ∪I_j; there are at most ηN+g ≤ 2ηN such κ, for N large. Or t ∈ E := cl π(W)∖∪I_j ⊂ Y∖K_δ. In the second case R(κ) ≥ δN/√n for N large, because N(W_t)+(b_2,…,b_n) contains a ball of radius δN. E is compact, E = Y∖∪I_j, and every point of E that is not an end point of an I_j is an interior point of E. So E is a finite union of intervals, |E| ≥ |Y|−η ≥ |Y|/2, and at least |Y|N/4 integers κ belong to the second case, for N large, uniformly in b; all of them are nodes.
In (1.1) keep only the m ∈ R for which m_1 belongs to the second case and m_3,…,m_n are first children (position 1). Then
 ‖R‖ ≥ C_0^nΣ_{κ second case}(1/r_1(κ))Σ_{j≤δN/√n}1/j ≥ C_0^n ln((|Y|N/4+1)/(2ηN+1))·ln(δN/√n) ≥ C_0^n ln(|Y|/(16η))·ln(δN/√n)
for N large, since at most 2ηN of the positions 1, 2, … are taken by the first case. So liminf_{N→∞}inf_b‖R‖/ln N ≥ C_0^n ln(|Y|/(16η)) for every η. Let η → 0. ∎

If W lies between a bounded domain Ω and cl Ω, then π(Ω) is an open interval and cl π(W) its closure. The sheet has L_N(W)/ln N → ∞ for *every* bounded W with interior points, but only under the assumption that an unrefereed inverse theorem (arXiv:2612.03970) is correct.

## 9. Proof of Theorem F

|F(x)−F(x')| ≤ Λ|x−x'|^α, F(x) = 0 for |x| ≥ A, A ≥ 1, M = max F ∈ (0,1]. Constants C, C_1, … depend on n, F, θ, not on N; N is large. {u} is the fractional part.

*(1) Equidistribution.* For the points k·θ mod 1, k in a box x+{0,…,K−1}^n, the discrepancy is D_K ≤ CK^{−1/(s+1)}, uniformly in x ∈ ℤ^n. *Proof.* For an integer h ≥ 1 let ‖·‖_ℤ be the distance to ℤ. |Σ_ke(hk·θ)| ≤ K^{n−1}min_j(2‖hθ_j‖_ℤ)^{−1} ≤ K^{n−1}√n h^s/(2c_0). By the Erdős–Turán inequality D_K ≤ C(1/h_1+Σ_{h≤h_1}h^{s−1}/K) ≤ C'(1/h_1+h_1^s/K); take h_1 = ⌈K^{1/(s+1)}⌉. ∎
Let K = ⌊N^{1/2}⌋ and η = 1/(2(s+1)); then D_K ≤ C_1N^{−η}. So every interval of ℝ/ℤ of length > C_1N^{−η} contains k·θ for some k in each such box.

*(2) A lattice of almost periods.* Let κ = η/2 ≤ 1/8, λ = N^κ, L = N^{1−κ}. By (1) there are w_i ∈ ⌊L⌋e_i+{0,…,K−1}^n and real δ_i with w_i·θ ≡ δ_i mod 1, |δ_i| ≤ C_1N^{−η}. Let A_0 = (w_1|…|w_n) = L(I+E); ‖E‖ ≤ CK/L ≤ CN^{−1/4} ≤ ½. Let δ = (δ_1,…,δ_n). For a ∈ {0,…,K−1}^n (1.2) gives ‖R_N‖ ≥ ‖S_a‖, S_a = {m ∈ ℤ^n : a+A_0m ∈ R_N}, and (a+A_0m)·θ ≡ a·θ+m·δ mod 1.

*(3) S_a comes from a superlevel set.* Let u = {a·θ}, and suppose M/4 ≤ u ≤ M/2. Let A_1 = 2(A+1), and
 Φ_a(x) = F(a/N+(I+E)x)−λδ·x, V_a = {x ∈ ℝ^n : |x| ≤ A_1, Φ_a(x) > u}.
Then S_a = ℤ^n∩λV_a. Indeed (a+A_0m)/N = a/N+(I+E)m/λ. If |m| > A_1λ, this vector has length ≥ A_1/2−√nN^{−1/2} ≥ A, so F = 0 there, and m belongs to neither set. If |m| ≤ A_1λ, then |m·δ| ≤ CN^{κ−η} < M/8, so u+m·δ ∈ (0,1) is the fractional part of (a+A_0m)·θ, and both conditions say u+m·δ < F(a/N+(I+E)m/λ).
Let g(x) = F((I+E)x). It has the Hölder constant 2Λ, and g(x) = 0 for |x| ≥ 2A. For |x| ≤ A_1, |Φ_a(x)−g(x)| ≤ Λ(√nN^{−1/2})^α+CN^{κ−η} ≤ C_2λ^{−α}, since N^{−1/2} ≤ λ^{−1} and N^{κ−η} = λ^{−1}.

*(4) Thin sections.* For 1 ≤ i ≤ n−1 let g_i(y) = max_{x∈ℝ^{n−i}}g(y,x), y ∈ ℝ^i, and μ_i(I) = |{y ∈ [−A_1,A_1]^i : g_i(y) ∈ I}|. g_i has the Hölder constant 2Λ. Let λ^{−1} ≤ δ ≤ 1, and let κ' ∈ ℤ^i be occupied for V_a (scale λ, b = 0), y = κ'/λ, and ρ_i(V_a;y) < δ. Then g_i(y) > u−C_2λ^{−α}; and g_i(y) ≤ u+C_2λ^{−α}+2Λδ^α, since otherwise Φ_a > u in a ball of radius ≥ δ of the section, about a maximum point of g(y,·). (There g > 0, so |x| < 2A < A_1 holds in this ball.) So |g_i−u| ≤ C_3δ^α on the cube y+[0,1/λ)^i. The cubes are disjoint, so the number of these κ' is at most λ^iμ_i([u−C_3δ^α,u+C_3δ^α]).

*(5) Choice of a.* For t = 2^{−j} let Bad_{i,t} be the set of the v ∈ ℝ with μ_i([v−2C_3t^α,v+2C_3t^α]) > t^{α/2}. By Fubini and Chebyshev |Bad_{i,t}| ≤ C_4t^{α/2}. Fix t_0 = 2^{−j_0}, independent of N, with Σ_iΣ_{t≤t_0}C_4t^{α/2} < M/8 (t dyadic). So there is u* ∈ [5M/16,7M/16] that lies in no Bad_{i,t}, t ≤ t_0. (The sets depend on N, because g does; the constants do not.) Let t_1 = ½λ^{−1/2}. By (1) there is a ∈ {0,…,K−1}^n with u = {a·θ} ∈ [u*−C_3t_1^α,u*+C_3t_1^α], since the length 2C_3t_1^α ≥ cN^{−ακ/2} is larger than C_1N^{−η}. For N large u ∈ [M/4,M/2]. For dyadic t with t_1 ≤ t ≤ t_0 we get
 μ_i([u−C_3t^α,u+C_3t^α]) ≤ μ_i([u*−2C_3t^α,u*+2C_3t^α]) ≤ t^{α/2}.
Let λ^{−1/2} ≤ δ ≤ 1. If δ ≤ t_0/2, take a dyadic t ∈ [δ,2δ): by (4) there are at most λ^it^{α/2} ≤ 2λ^iδ^{α/2} occupied κ' ∈ ℤ^i with ρ_i < δ. If δ > t_0/2, use the trivial bound Cλ^i ≤ C'λ^iδ^{α/2}. So (T) holds for V_a with γ = α/2 and a constant independent of N. (2.3) holds: about a maximum point of g we have g > 3M/4 in a ball of radius (M/8Λ)^{1/α}, and there Φ_a > M/2 ≥ u.

*(6)* Theorem 1 (main case, V = V_a, b = 0) gives ‖R_N‖ ≥ ‖S_a‖ ≥ c(n,α/2)(ln λ)^n = c(n,α/2)κ^n(ln N)^n, κ = 1/(4(s+1)). ∎

## 10. What remains open

After Theorems A–F the conjecture is settled for every bounded W that has *one good window* (Corollary G), and for all bounded semialgebraic and subanalytic sets with interior points; in the lattice form also for the halos of Theorem F. For all other sets it stays open. In detail:

1. **General W; every n ≥ 2, already n = 2.** By item (i) of the sheet the conjecture is equivalent to the lattice statement: ‖R‖ ≥ c(C)(ln N)^n for Q_N ⊂ R ⊂ [−CN,CN]^n, N ≥ N_0(C), where Q_N = {0,…,N−1}^n; and if it fails, it fails for a set W = [0,1)^n∪Z with Z countable. *What a counterexample has to avoid.* Let ‖R_j‖ = o((ln N_j)^n) with Q_{N_j} ⊂ R_j ⊂ [−CN_j,CN_j]^n, N_j → ∞. Fix ε, h, c > 0. For large j there are no ball B(q,M) with M ≥ N_j^ε and no set V for which q is a good exposed point with radius M (all lengths in (5.1) and (G) measured in units of M, with the constants h and c) such that R_j∩B(q,M) and ℤ^n∩V∩B(q,M) differ in at most M^{n−ε} points. (Theorem B and the proof of Theorem C at the scale M.) In particular, near every vertex of Q_{N_j} and for every M ∈ [N_j^ε,N_j/2] the ball of radius M about the vertex contains more than M^{n−ε} points of R_j∖Q_{N_j}. For n = 2 this agrees with item (iv) of the sheet, which says more about the vertices; for n ≥ 3 it is new.
2. **Bounded open sets and bounded domains, already n = 2.** Open are those without a good window: near every locally exposed point of the closure of W, and of the complement, W is not of type (K) or (C), not even up to a set of upper Minkowski dimension < n. The model case is a domain with exponentially thin cusps at all places and at all scales, inwards and outwards. For all bounded domains Theorem E gives growth faster than ln N; I know nothing better in general. Exponentially thin cusps are harmless as long as one good window is left.
3. **Bounded sets definable in o-minimal structures that are not polynomially bounded, n ≥ 3** (for example if the exponential function is definable). In the plane item (iv) of the sheet covers sets bounded by finitely many C² arcs.
4. **The lattice statement for other sets of positive density near all vertices:** halos {k : {k·θ} < F(k/N)} with θ not Diophantine, several frequencies, profiles that oscillate at scales below N^{1−ε}.
5. **Constants.** Can c(W) be replaced by c(n) for all W? Here c depends on c in (K) and on α; it is c(n) for sets with uniform interior cones and for polyhedra.

## 11. Comparison with the sheet N223 and the literature

| | n = 2 | n ≥ 3 |
|---|---|---|
| A(ii) | Contained in (ii): at an extreme point in a lattice direction the horn gives sections ≥ κs^{1/α}, so L_N ≥ (C_0²α/48)ln²N. | New as far as I can tell. Known before: convex sets (Yudin); polyhedra (see D(i)); a piece of the boundary with non-zero curvatures (Liflyand; Liflyand–Ramm–Zaslavsky; growth N^{(n−1)/2}); on the sheet: sets that are convex near an extreme point in a lattice direction. |
| A(i) | For John domains contained in (ii): the curve from a point near the extreme point crosses every level near it at a point with a large ball. New for other sets with (K), for example unions of similar pieces that accumulate at every extreme point, with gaps or with very thin necks between them (then (ii) needs *every* section near the extreme point to be fat). | New as far as I can tell. |
| B | (iv) had: a clean corner, a convex cap. New: any corkscrew, Lipschitz or Hölder type exposed point, not only extreme in a lattice direction. | New. Known: localization at a vertex for polyhedral sets with integer vertices (Travaglini 1993). |
| C | (iii) had: extra points on ≤ N^{1−ε} lines. New: any N^{2−ε} added or removed points. | Same: (iii) had ≤ N^{1−ε} hyperplanes and W_0 convex. |
| D | Known in substance: (iv) for sets bounded by finitely many C² arcs, polygons (Nazarov–Podkorytov). | (i) Liflyand 2006, (6.1), states the order for "each polyhedron"; the proofs found by the project cover convex polyhedra (Belinsky, Baiborodov with Yudin) and unions of convex polyhedra with integer vertices around the origin (Podkorytov, Travaglini). Here: all polyhedra, real N, all translations, constant c(n). (ii) New as far as I can tell. |
| E | The sheet has it only conditionally (but for all W with interior points). Unconditional here for domains. | Same. |
| F | (vi) with F = 1 on a disc, and the remark on Hölder F ≢ 0. Second proof. | New. The case n ≥ 3 was listed as open in `AUDIT.md`. |

Theorem L (almost every superlevel set; checked separately) follows from Theorem 1 as well: if ρ_i(p_κ) < δ and κ is occupied, then |max_xF(·,x)−u| ≤ CΛδ^a on the cube of κ, and for almost every u this set of cubes has the measure O(δ^a).

**Credits.** McGehee–Pigno–Smith (1.0); Hanson (1.1), whose Theorem 1.3 is the case in which *all* fibres are large; Yudin, decomposition into fibres; restriction to cosets and localization by windows are standard (Liflyand 2006, Lemma 4.2; Travaglini 1993; the paper `lattice-lebesgue`). The idea to count bad fibres comes from the blind reconstruction A of this target and from `lead_level_sets.md`; the form of Theorem 1 with positions and weights is that of `blind_reconstruction_B.md`, Proposition 2 (the recursion of bad sets in `lead_level_sets.md` would do as well). The passage from (K) to (i) of Lemma 2 is the standard estimate for porous sets.

**Tests** (`code_audit_B/`; no proof depends on them). `criterion_T.py`: thin sections of a non-convex polyhedron and of a union of 60 cubes in ℝ³, N ≤ 128: number/(N^iδ) between 2 and 11.1; for the cusp |x_1| < x_3³, |x_2| < x_3² the predicted exponents are confirmed for N ≤ 4096. `coset_and_corkscrew.py`: thin rows of unions of up to 4000 discs of radius ≥ 0.01, N ≤ 10⁵; the least Q with a free class in Theorem C, n = 2, 3 (always far below N^{1−ε/2n}). `norms.py`: restriction to cosets on random sets. `halo3.py`: Theorem F for n = 2, 3, N ≤ 10⁶: S_a computed from its definition agrees at all points with the superlevel set of Section 9(3); at most 8 % of the nodes have fewer than λ^{1/2} children.

**What to check first.** (1) Theorem 1(c): the weight of the poor nodes. (2) Lemma 2(ii): (Q), the lower bound for |a_l|, and the tubes. (3) Section 5: T depends on N; (K), (C), (5.1) must hold with constants independent of N; the complement. (4) Section 7: e(δ) → 0, the power rate, Lemma 3 for the family ∂Z_δ. (5) Section 9(5): the level u* must be good for all dyadic t at once, and a exists.
