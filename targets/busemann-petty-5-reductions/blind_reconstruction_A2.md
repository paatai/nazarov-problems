Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): Theorems D and E

Started 2026-12-22, 00:19 PT. First version saved 00:27 PT, completed 00:33 PT (§7 added, no change in §§1–6).
Input: `blind_statements_A2.md` (md5 07d21fbd9fb4996a3e91fb941b20512c), `blind_statements_A.md` and my own report `blind_reconstruction_A.md`. No constructor file and no audit file was opened.

## Verdict table

| claim | verdict | where |
|---|---|---|
| (D1) ∫Φ(‖x‖_K)ψ dμ_M = 0 | VALID, proved | §2 |
| (D2) μ_M ≥ c\|x\|^{−n−1}dx ⇒ ellipsoid | VALID, proved | §3 |
| (D3) pinching θ² < (n+1)/n ⇒ ellipsoid | VALID, proved; the weaker condition θ² < n/(n−1) is enough | §4 |
| (E), n ≥ 2, constant √6 | VALID, proved | §5 |
| (E), n = 3, constant 1.3 | VALID, proved with exact arithmetic; the bound C < 0.886\|K\| is not needed | §5 |

No correction of the statements is necessary.

Notation. N = ‖·‖_K; M is a positive definite symmetric matrix, Δ_M = Σm_ij∂_i∂_j; ν and S_K as in the first report. From the first report I use: ψ ≥ 0 (A1); ∫F(N)dΔ_Mψ = 0 for F∈C^∞([0,∞)) with compact support and constant near 0 (A2); K is an ellipsoid iff ψ = 0 (A3, n ≥ 3).

## 1. Two tools

**(T1) Chain rule.** For f∈C^∞((0,∞)), on ℝⁿ∖{0},

  D²(f(N)) = f″(N)∇N⊗∇N dx + f′(N)D²N,

where D²N is a matrix of Radon measures because N is convex.
Proof. Let N_ε be mollifications of N. On a compact subset of ℝⁿ∖{0}: N_ε → N uniformly, |∇N_ε| ≤ Lip N and ∇N_ε → ∇N a.e., D²N_ε ≥ 0 has bounded mass and D²N_ε dx → D²N weakly. Pass to the limit in D²f(N_ε) = f″(N_ε)∇N_ε⊗∇N_ε + f′(N_ε)D²N_ε. ∎

With f(r) = r^{1−n}:

(1.1)  μ_M = (n−1)[ n N^{−n−1}⟨M∇N,∇N⟩dx − N^{−n}Δ_M N ],

a locally finite signed measure on ℝⁿ∖{0}.

**(T2) Homogeneous measures.** Let λ be a signed Radon measure on ℝⁿ∖{0} that is homogeneous of degree d: ∫φ(x/t)dλ(x) = t^d∫φ dλ for φ∈C_c(ℝⁿ∖{0}), t > 0. Then there is a number c with ∫f(N)dλ = c∫_0^∞f(r)r^{d−1}dr for all f∈C_c((0,∞)).
Proof. The image λ_N of λ under N is a signed Radon measure on (0,∞) with ∫f(r/t)dλ_N(r) = t^d∫f dλ_N. So r^{−d}dλ_N(r) is invariant under r ↦ tr. In the variable log r it is translation invariant, hence a multiple of Lebesgue measure: r^{−d}dλ_N = c dr/r. ∎

Degrees: dx has degree n; multiplication by a continuous function that is homogeneous of degree k (or by a bounded Borel function of degree 0, for absolutely continuous λ) adds k; Δ_M N has degree n−1, since ∫φ(x/t)dΔ_MN = ∫N(x)t^{−2}(Δ_Mφ)(x/t)dx = t^{n−1}∫N Δ_Mφ.

## 2. (D1)

By (T2) there are numbers a and b with, for f∈C_c((0,∞)),

  ∫f(N)ψ⟨M∇N,∇N⟩dx = a∫_0^∞f(r)rⁿdr,  ∫f(N)ψ dΔ_MN = b∫_0^∞f(r)r^{n−1}dr.

**Claim: b = na.** Let F∈C^∞([0,∞)) be nonincreasing, constant near 0, with compact support, F ≢ const. φ = F(N) is Lipschitz with compact support, and by (T1) Δ_Mφ is a finite measure with compact support in ℝⁿ∖{0}. Both ∫φ dΔ_Mψ and ∫ψ dΔ_Mφ are equal to −∫⟨M∇φ,∇ψ⟩dx (mollify φ in the first integral and ψ in the second one: uniform convergence on compact sets, and L¹ convergence of the gradients). So by (A2) and (T1)

  0 = ∫F(N)dΔ_Mψ = ∫ψ dΔ_M(F(N)) = a∫F″(r)rⁿdr + b∫F′(r)r^{n−1}dr = (b − na)∫_0^∞F′(r)r^{n−1}dr,

where the last step is an integration by parts (F′ has compact support in (0,∞)). The last integral is negative. So b = na.

**End.** By (1.1), for Φ∈C_c((0,∞)),

  ∫Φ(N)ψ dμ_M = (n−1)[ na∫Φ(r)r^{−n−1}rⁿdr − b∫Φ(r)r^{−n}r^{n−1}dr ] = (n−1)(na − b)∫_0^∞Φ(r)dr/r = 0. ∎

*General form (for control).* The same computation with Steps 4 and 5 of §2 of the first report, which hold for every K = −K, gives for every K, every C and every M

(2.1)  ∫Φ(N)(h_{ΠK} − C N)dμ_M = (n−1)∫_0^∞Φ(r)dr/r · ∫_{S^{n−1}}(A_K(v) − C/h_K(v))⟨Mv,v⟩dS_K(v).

Equation (1) says that the last bracket vanishes.

## 3. (D2)

Let μ_M ≥ c|x|^{−n−1}dx, c > 0. Take Φ ≥ 0, Φ ≢ 0. Since ψ ≥ 0,

  0 = ∫Φ(N)ψ dμ_M ≥ c∫Φ(N)ψ|x|^{−n−1}dx ≥ 0.

So ψ = 0 a.e. on the open set {Φ(N) > 0}, which meets every ray from 0. ψ is continuous and homogeneous of degree 1, so ψ = 0 and K is an ellipsoid by (A3). ∎

*Remarks.* (a) The same argument shows: if μ_M ≥ 0 for one M, then ψ = 0 on supp μ_M; so μ_M ≥ 0 and supp μ_M = ℝⁿ∖{0} are enough. (b) The hypothesis is not void: for the unit ball and M = I, μ_I = (n−1)|x|^{−n−1}dx. By (1.1), μ_M ≥ 0 forces D²N to be absolutely continuous and bounded on compact sets of ℝⁿ∖{0}, so (D2) says nothing about polytopes. (c) n ≥ 3 is necessary, see §6.

## 4. (D3)

Let E = ½N², of class C^{1,1} on ℝⁿ∖{0}; then N = (2E)^{1/2} is C^{1,1} there as well, all second derivatives exist a.e. and D²N is absolutely continuous. A.e. D²E = ∇N⊗∇N + N D²N, so by (1.1) μ_M has the density

(4.1)  (n−1)N^{−n−1}[ n⟨M∇N,∇N⟩ − NΔ_MN ] = (n−1)N^{−n−1}[ (n+1)⟨M∇N,∇N⟩ − Δ_ME ].

Let G₀ also denote the matrix of the form, S = G₀^{1/2} and M = G₀^{−1}. At a point x where D²E(x) =: H exists, put H̃ = S^{−1}HS^{−1} and x̃ = Sx. Then θ^{−1}I ≤ H̃ ≤ θI. Differentiating ∇E(tx) = t∇E(x) at t = 1 gives Hx = ∇E(x) = N∇N, and ⟨Hx,x⟩ = N². So with the unit vector e = H̃^{1/2}x̃/|H̃^{1/2}x̃|

  α := ⟨M∇N,∇N⟩ = |H̃x̃|²/⟨H̃x̃,x̃⟩ = ⟨H̃e,e⟩ ≥ θ^{−1}, Δ_ME = tr(MH) = tr H̃.

*With the constant of the statement:* tr H̃ ≤ nθ, so the bracket in (4.1) is ≥ (n+1)/θ − nθ > 0 iff θ² < (n+1)/n.

*Better:* complete e to an orthonormal basis e = e₁,…,e_n. Then tr H̃ = α + Σ_{i≥2}⟨H̃e_i,e_i⟩ ≤ α + (n−1)θ, and the bracket is ≥ nα − (n−1)θ ≥ n/θ − (n−1)θ, which is positive iff θ² < n/(n−1).

In both cases μ_M ≥ c′N^{−n−1}dx ≥ c|x|^{−n−1}dx with c > 0, because N(x) ≤ const·|x|. (D2) finishes the proof. ∎

So (D3) holds under the weaker assumption **θ² < n/(n−1)** (for n = 3: θ² < 3/2 instead of 4/3). I did not try to find the best pinching constant.

## 5. Theorem E

**Section profiles.** Let u∈S^{n−1}, h = h_K(u), A = A_K(u), a(s) = |K∩{⟨x,u⟩ = hs}|/A for s∈[−1,1], b = a^{1/(n−1)}. By the Brunn–Minkowski theorem b is concave on [−1,1]; it is even and b(0) = 1. So on [0,1] b is nonincreasing and 1−s ≤ b(s) ≤ 1. By Fubini |K| = 2hA∫_0^1a ds, and for q(u) := ∫_K⟨x,u⟩²dx we have q(u) = 2h³A∫_0^1s²a ds. Because hA = C by (1),

(5.1)  ∫_0^1a ds = κ := |K|/(2C) **does not depend on u**, and q(u) = 2C h_K(u)² m(u), m(u) := ∫_0^1s²a(s)ds.

q is a positive definite quadratic form. Suppose m₋ ≤ m(u) ≤ m₊ for all u, where m_± > 0 depend only on n and κ. Let 𝓔 be the ellipsoid with h_𝓔² = q/(2Cm₊). Then h_𝓔² ≤ h_K² ≤ (m₊/m₋)h_𝓔², i.e.

(5.2)  𝓔 ⊂ K ⊂ (m₊/m₋)^{1/2}𝓔.

**Comparison principle.** If f₁, f₂ ≥ 0 have the same integral over [0,∞) and f₁ − f₂ ≥ 0 on [0,s₁), ≤ 0 on (s₁,∞), then ∫s²(f₁−f₂)ds = ∫(s²−s₁²)(f₁−f₂)ds ≤ 0.

**All n ≥ 2: κ³/3 ≤ m ≤ 2κ³.** Extend a by 0 to (1,∞).
 * Lower bound: 0 ≤ a ≤ 1 and κ ≤ 1. Compare f₁ = 1_{[0,κ]} with f₂ = a: f₁ − f₂ ≥ 0 on [0,κ), ≤ 0 on (κ,∞). So κ³/3 ≤ m.
 * Upper bound: compare f₁ = a with f₂ = e^{−s/κ} (integral κ). On [0,1) the function log a(s) + s/κ = (n−1)log b(s) + s/κ is concave and vanishes at s = 0, so it is ≥ 0 on an interval [0,s₁) and < 0 after it; for s > 1 a = 0. So m ≤ ∫_0^∞s²e^{−s/κ}ds = 2κ³.

So m₊/m₋ = 6 is allowed in (5.2): 𝓔 ⊂ K ⊂ √6·𝓔. ∎

**n = 3, sharp bounds of m for given κ.** Now a = b², 1−s ≤ b ≤ 1, so κ∈[⅓,1]. Let β∈[0,1] be the solution of 1 − β + β²/3 = κ and t = β(3−β)/2∈[0,1], so that 1 − 2t/3 = κ.
 * Upper bound: f₂ = (1−βs)² on [0,1] has integral κ. b − (1−βs) is concave on [0,1] and vanishes at 0, so it is ≥ 0 on an interval [0,s₁) and ≤ 0 after it. So m ≤ m₊ := ∫_0^1s²(1−βs)²ds = 1/3 − β/2 + β²/5.
 * Lower bound (t > 0; for t = 0 a ≡ 1): f₁ = b_*², b_* = 1 on [0,1−t], b_*(s) = (1−s)/t on [1−t,1], has integral 1−t+t/3 = κ. b_* − b ≥ 0 on [0,1−t]; on [1−t,1] b − b_* is concave and ≥ 0 at s = 1, so the set {b ≥ b_*}∩[1−t,1] is an interval that contains 1. So m ≥ m₋ := (1−t)³/3 + ∫_{1−t}^1s²(1−s)²t^{−2}ds = 1/3 − 2t/3 + t²/2 − 2t³/15.

**Claim: m₊ < 1.69 m₋ for every β∈[0,1].** p(β) = 1.69·m₋(β(3−β)/2) − m₊(β) is a polynomial of degree 6 with rational coefficients. `code_blind_A/e_profile_exact.py` checks in exact rational arithmetic that all Bernstein coefficients of p are positive on each interval of a partition of [0,1] into 5 dyadic intervals. A polynomial on [a,b] is a convex combination of its Bernstein coefficients, so p > 0. (The largest value of (m₊/m₋)^{1/2} is 1.29961…, near β = 0.55, κ = 0.551.) With (5.2): 𝓔 ⊂ K ⊂ 1.3·𝓔. ∎

*Remarks.* (a) The bound C < 0.886|K| is not needed: the constant 1.3 works for all κ. With C < 0.886|K| and C ≥ ¾|K| (first report, (B1)+(B4)) κ is in [0.5643, 0.6667], and (m₊/m₋)^{1/2} is 1.2989 at the left end and 1.2583 at the right end. (b) For n ≤ 6 the first part is weaker than John's theorem (𝓔 ⊂ K ⊂ √n·𝓔 for every K = −K); its content is that √6 does not depend on n. For n = 3 John's constant √3 = 1.732 is replaced by 1.3. (c) Written with A_K instead of h_K, the bounds κ³/3 ≤ m ≤ 2κ³ are |K|³/12 ≤ A_K(u)²q(u) ≤ |K|³/2, the known comparison of central sections with the inertia form; (1) turns it into a comparison of h_K² with q.

## 6. Special cases and numerical control

* **n = 2 shows that n ≥ 3 is needed in (D2), (D3).** For n = 2, (1) reads 2h_K(u)ρ_K(Ru) = C with the rotation R by π/2, and h_{ΠK}(x) = 2h_K(Rx) = C‖x‖_K, so ψ = 0 for every solution. But there are solutions which are not ellipses (Radon curves). They can be as C²-close to the circle as we like: change the unit circle by a small smooth perturbation with compact support in the open first quadrant and define the arc in the second quadrant by ρ_K(φ+π/2) = 1/h_K(φ), 0 ≤ φ ≤ π/2. So the hypotheses of (D2), (D3) hold with θ close to 1 and the conclusion fails. In the proofs, n ≥ 3 enters only through (A3).
* **Theorem E on a solution that is not an ellipse.** The regular hexagon satisfies (1) for n = 2: κ = ¾. For concave b = a and κ = ¾ the sharp bounds (constructed as for n = 3) are m₊ = 5/24, m₋ = 5/32, so (m₊/m₋)^{1/2} = 2/√3. This is exactly circumradius/inradius of the hexagon; the method loses nothing there.
* **(D1), (2.1).** `code_blind_A/d_identity_check.py` tests the spherical form of (2.1) for n = 3 on 5 smooth bodies {Σ⟨x,a_i⟩⁴ ≤ 1} that do not satisfy (1), with random M, separately for h_{ΠK} and for N. Relative differences at most 2.4e−6 (quadrature of |⟨·,·⟩|) and 6e−8.
* **Profiles.** 20000 random concave profiles satisfy the four inequalities for m (`e_profile_exact.out`).

## 7. Sources and literature (searched after the proofs were saved, 00:27–00:30 PT)

* *Imported in this report:* only the Brunn–Minkowski theorem, standard facts on convex functions and measures, and (A1)–(A3) of the first report. Sources of the theorems behind (A3) are listed there.
* *(E), profile bounds.* κ³/3 ≤ m ≤ 2κ³ is the known sharp one-dimensional inequality 1/12 ≤ f(0)²∫t²f ≤ 1/2 for even log-concave probability densities f: D. Hensley, *Slicing convex bodies — bounds for slice area in terms of the body's covariance*, Proc. Amer. Math. Soc. 79 (1980), 619–625, Theorem 1′ with J = 1 and Lemmas 2 and 4 (read; the constants there are 12^{−1/2} and 2^{−1/2}, with the same two extremal profiles as in §5). M. Fradelizi (1999) removed the symmetry assumption; the survey of B. Klartag and V. Milman on the slicing problem, formulas (9)–(11), states the resulting factor √6 for two central sections of an isotropic body. So (E) with √6 is this inequality combined with (1). I did not find (E) itself, nor the constant 1.3 for n = 3, in the papers that I saw.
* *(D).* I did not find (D1)–(D3) in the papers that I saw. Closest result: M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, arXiv:2101.08384: for n ≥ 3 a solution of (1) that is sufficiently close to the ball in the Banach–Mazur distance is an ellipsoid. That theorem needs only C⁰-closeness but gives no explicit neighbourhood; (D3) needs a two-sided bound of second derivatives but has an explicit constant. Neither one contains the other. The same paper states that for n = 2 there are non-elliptic solutions arbitrarily close to the disc (Radon curves), in agreement with §6.
* The search was short (six queries), so "not found" is not a proof of novelty. No search result came from a copy of this repository.
