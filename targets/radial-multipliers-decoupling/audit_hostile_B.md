Curated by Paata Ivanisvili

# Hostile audit of constructor_B.md (target radial-multipliers-decoupling)

**Version audited:** `constructor_B.md`, 708 lines, finished 23:38 PT, December 21, 2026, md5 `3158b6e862d1f1d343fea58f16677759`; statements `blind_statements_B.md`, md5 `e87fd72cb632e810904c5dc721e0f3a7`.
**Auditor:** constructor A of the same target. My own file was finished at 23:15 PT, before I opened B's file. I have not read any other audit or reconstruction in this folder.
**Time of the audit:** 00:05–00:16 PT, December 22, 2026.

## 1. Verdict

**VALID**, for all six theorems as stated:
* Theorems 1–5 for p < p₁ = 2(d+1)/(d+3) (q > q₁ in Theorem 5), unconditionally: the only deep inputs are Bourgain–Demeter, Theorem 1.2, and for Theorem 4 also Heo–Nazarov–Seeger (2011), Corollary 1.3;
* Theorems 1–5 for p < p_c = 2d/(d+1) under the hypotheses (LS)_d and (RS)_d as formulated there;
* Theorem 6 under (LS)_d alone.

I read every line, including Appendix A, and redid every computation. I found no gap and no wrong constant or exponent. Two small textual fixes are listed in Section 3; they do not touch a claim. No statement of an unrefereed text is used without proof: Appendix A proves everything that the case d = 3 needs.

## 2. Table

| Item | Verdict | What I checked |
|---|---|---|
| Section 3: coordinates, masks, (3.4) | VALID | π_{ω_θ(v)}P = b+⟨z,v⟩−aκ_D(v); Hess κ_D ≥ I; \|P\| ≤ 4D²\|L_{D,θ}P\| from y = D²aθ+Dz, r = b−D²a; b_{+,0}b_{−,0} = 1. The masks b_θ = β∗1_{∪} have Fourier support in \|·\| ≤ c₁ and derivatives bounded uniformly. |
| Prop. 4.1, Step 1 | VALID, sketchy | see fix F1. (#Θ)^{1/2−1/q₁} = (#Θ)^{1/(d+1)}. |
| Step 2, decoupling inside a cap (4.4) | VALID | ρ²−\|ξ\|² = 4pm̄−\|ξ′\|²; S = (p,D′²m̄,D′ξ′) multiplies the form by D′²; \|m̄\| ≤ C/D′²; the coordinate ω′/(1+ω₁) is multiplied by D′. Image sectors: width D′/D″, thickness (D′/D″)². Agrees with my Lemma 1.1, which was written independently. |
| Step 3, one cap (4.5) | VALID | L²: Z^{1/2} (Plancherel for fixed r); L^∞: Z^{−s}. Interpolation: Z^{1/q−s(1−2/q)} = Z^{d/q−s} = Z^{−κ/2}, κ = (d−1)/(d+1). With the number (Z^{1/2}/D)^{d−1} of caps the powers of Z cancel and D^{−κ} remains. |
| Step 4, masks | VALID | Frequency of a mask factor: (βθ_l+ζ/D_l+αθ_l/D_l²,β), ζ ⊥ θ_l. ⟨ξ,θ_i⟩ = ρ′+O(D_i^{−2}), because ⟨ζ_l,θ_i⟩/D_l = O(D_i^{−1}D_l^{−1}). The product of the factors (D_i/D_{i−1})^{κ+ε} is D_j^{κ+ε}, cancelled by (4.5). Σλ_θ⃗^q ≤ 1. |
| Steps 5, 6: (4.6), (S_q) | VALID | R^{(d−1)/(2(d+1))} = R^{κ/2}, κ/2 = (d−1)/2−d/q₁. s+1/q+(d−1)/2−d/q = (d−1)/q′. |
| Prop. 4.2 (conditional) | VALID | Flat extension from (LS): the kernel of e^{2πiT\|D\|}η(\|D\|) is \|x\|^{−s}(φ(T−\|x\|)+O(1/R)); \|(R+t)ω−y\| = R+t−⟨y,ω⟩+O(Z²/R); R^{−s+1/q+(d−1)/q} = 1 as s = d/q_c. Error Z^{(d+1)/q}·Z³/R ≤ C. Vector-valued (RS) by random signs: scalar Khinchin on the left, ℓ²-valued on the right. |
| Prop. 5.1: recursion | VALID | x_i = ς(1−(2/q)^i) solves x_i = (1+2x_{i−1})/q because ς(q−2) = 1. |
| Lemma 5.2 | VALID | (i) R/20−3R/120 = R/40. (ii) \|P_ℓ\| ≥ 0.94R−0.125R−0.053R. (iii) convexity gives \|∇P_ℓ\| ≥ \|a\|\|v−v₀\|. Bound (1+\|ℓ\|)^{−s}. |
| 5.2, masses (5.4), (5.5) | VALID | Every v-derivative of w_P, of Δ_P and of 𝐛 costs O(Z/D); D_{i−1} ≤ Z_{i−1}. (5.4) uses (5.3) of the previous step and Z/D ≤ U^{−M} ≤ μ. |
| 5.3, (5.6), (M1), (M2) | VALID | Selection in decreasing order of the radius gives 3H_j; 2H_j−4 ≥ H₀; decay of β at distance ≥ H₀ ≥ 100U^{δ/8}. |
| 5.4, retained part | VALID | 7H_j(1+2+4) = 49H_j. L^{−1}_{D,θ}𝓑(x_j,7H_j) has diameter ≤ 56D²T ≤ Z_i, so it meets O(1) cubes. If (ω,t) ∉ 𝓤_Q, then for each θ either b_θ(L_{D,θ}P) or φ_i(t−π_ωP) is negligible. Hölder with (5.7): (Aμ²/E)^{1/q} ≤ Aμ_i. Total loss (C′Z_k^{ε₁})^k, ε₁ chosen after Γ. |
| 5.5, removed part | VALID | (5.8): transform φ̂(ρ)ψ̂(ρ−η)e^{−2πi(ρ−η)w}, ψ̂ = 1 on the c₁-neighbourhood of supp φ̂. Taylor remainder O(U^{−MJ}). Dense indices: (M1) for the derivatives as well. Errors O(U^{−2K})X^{d+1}#Q. (5.9): non-dense index, 2H ≤ T, Σ H^{1−s} ≤ C log T for s ≥ 1. Λ_*μ = E. |
| Lemma 6.1 | VALID | σ̂_r(ρ)σ̂(ρ\|x\|)ρ^{d−1} = (r/\|x\|)^s·…; opposite signs give φ(\|x\|−r)(1+O(1/r)). (b): \|x−y\| = A−⟨ω,e⟩+O(Z²/L). For d = 3 the formula is exact: F_P = (r/R)(φ(R−r)−φ(R+r)). |
| Lemma 6.2 | VALID | Bipolar coordinates: dx = (vw/D₀)h^{d−3}dv dw dσ(ϑ); h² ≤ 3vwδ/D₀ from the ordering of the three lengths; each derivative costs 1/δ; Taylor polynomial at v = r is annihilated since φ̂ vanishes near 0. Tested numerically for d = 3, 4, 5 (Section 4). |
| Prop. 7.1 (d ≥ 4) | VALID | Near cubes: X^{d+5}L^{−2}D² ≤ 1. (i) Σ_{V≥X}uV·V^{−s}. (ii) t^s·ut(L/t)^{d−1} = uL^{2s}t^{1−s}, 𝗁 ≥ V−2t. Choice B ≥ 4J₁+2. Product structure is not used. |
| Prop. 7.2 (d = 3) | VALID | L^{−1/40+1/250} absorbs u𝔩(uL)² since u ≤ L^{β₀/100}. |
| (8.1)–(8.3), Prop. 8.1 | VALID | ς(2−p_♯) = p_♯−1, so λ^{−1}E^{−ς} = λ^{−2}E = λ^{−p_♯}. L₀ is a power of U with exponent depending on d, q, k, δ only. Hypothesis (7.2) is (5.2) with X = X_i, D = D_i, A_* = CU^{δ′}E. |
| Theorem 8.2, Cor. 8.3 | VALID | κ = (1−δ)/p−1/p_♯ > 0. 2^{ℓd} points in a ball of radius ≤ 2^ℓ ≤ L give density c2^{ℓ(d−1)}. |
| Prop. 9.1 | VALID | Scaling: 2^{−kd−kd/p+2kd/p} = 2^{−kd/p′}. Terms k < −ℓ: (9.1) and the factor 2^{−10d\|k\|}. For d = 3 all functions stay products. |
| Theorems 1, 2 | VALID | (F1)–(F4), atoms, short range (support in 1.4 side(W) ≤ 1.5 side(W)), long range (10.1) = Prop. 9.1(a). Compared with HNS, Section 7: same argument, new input. |
| Theorems 3, 4 | VALID | ψ of [HNS II] is in Ψ₀. Corollary 1.3 of [HNS II] is quoted correctly; an exponent p₁ ∈ (p,p_♯) exists. |
| Lemma 12.1, Theorem 5 | VALID | −1−d/p+(d−1)/p−s+(1+d)/p = d/p−1−s = α. Duality (12.3); sets Ω_j(t), side(W) = 2^{ℓ−k}, 0 ≤ ℓ ≤ k. A complete proof, not only a reference to HNS, Section 10. |
| Theorem 6 (conditional) | VALID | (13.1) from interpolation of (LS)_d with L^∞; 2^{−k}R^{1+σ_q+ε}(1+2^{−k}R)^{−N} sums to 2^{k(σ_q+ε)}. Step 4: supp 𝖪′_j ⊂ {\|z\| ≤ 2^{−i−9}} for j > i+2k+10; sharp function estimate (13.3); q > 2. |
| Lemma A.1 | VALID | Each a occurs with at most two b. Same as my Lemma 7.1. |
| Lemmas A.2, A.3 | VALID | V³l^{−3}·√V; Hölder with binom(d_z,3). |
| Lemma A.4 | VALID | B₂ ≤ CuVS². 7/6−19/20+2/3 = 53/60 < 57/60. Geometric mean V^{−1/40}. Lt = L²/S, L²W_t = S²M_t. |
| Prop. A.5 | VALID | Step 1: exponents −α/2 and β₀−α/2 = −7α/16. (A.5): ∫_{S²} gives 2 sin(2πD₀ϱ)/(D₀ϱ). (A.6): four cases; 𝖡c_* = 1/4, 8𝖡β₀ = 1/2. (A.8): product formula for sines, factor (4br/D₀)·(1/2)·(1/(2b)). Induction on the number of groups; the constant closes because it enters as (1+A₀)^{1/2}; nothing depends on the number of scales. |
| Section 14, optimality | VALID | κ(r) = r^{−(d+1)/2}e^{2πir} on [1,R]: L^{p_c} norm (log R)^{1/p_c}, multiplier of size log R. |

## 3. Fixes (textual; no claim changes)

**F1 (Prop. 4.1, Step 1).** The passage from the cited theorem to (4.3) should be written out, because it is the only deep input. Text: *Choose finitely many radial cutoffs so that all supports lie over {λ ≤ |ξ| ≤ 1.2λ}, and dilate so that they lie over {1 ≤ |ξ|² ≤ 2}. There are O(1) partitions of S^{d−1} into caps of diameter ≈ δ^{1/2} such that every cap {|ω−θ| ≤ C₀δ^{1/2}} is contained in a cell of one of them, with cells of diameter C(C₀)δ^{1/2} (shifted grids in charts). Split Θ accordingly. For each family the Fourier restriction of ΣF_θ to the piece over a cell is the sum of the O(1) functions F_θ assigned to that cell. Apply the theorem with C(C₀)δ in place of δ, and the triangle inequality.*

**F2 (Section 14, item "Optimality").** "without a stronger local estimate (L_q)" should read "without stronger local estimates (L_q) **and (S_q)**", since Section 8 uses both.

*Optional:* (a) add S. Lee, A. Seeger, *Lebesgue space estimates for a class of Fourier integral operators associated with wave propagation*, Math. Nachr. 286 (2013), 743–755 (variable coefficients, same range q > 2(d−1)/(d−3)), to the entry N219. Beltran–Roos–Rutar–Seeger, arXiv:2501.12805 (January 2025), and Roos–Seeger, arXiv:2511.11283v2 (May 2026), still quote this range as the known endpoint range for d ≥ 4. (b) In 5.2 say that the profiles φ₀,…,φ_{k−1} may all be equal to one function.

## 4. Attempts to break the proof

* *Order of constants.* δ → k → B, M, Γ → ε₁ → C₀ of (S_q), L₀ = U^{Γ′}. None depends on U, u, λ, i, the number of scales, or the sets.
* *Circularity in 5.4/5.5.* The mask m_i is built from the masses of step i−1 only; (5.2) uses (5.3)_{i−1}, and (5.3)_i uses (L_q) with the i masks. No circle.
* *Numerics for Lemma 6.2.* 𝐚 = 1, r = 300, r′ = 180, d = 3, 4, 5, D₀ from 90 to 520, φ̂ a smooth bump on 1 < |ρ| < 2: the scalar product divided by (rr′)^s(1+D₀+|r−r′|)^{−s} is at most 0.25 (d = 5), 0.16 (d = 4), 0.015 (d = 3) near tangency, at most 1.4·10^{−4} for 𝗁 = 10 and at most 4.1·10^{−7} for 𝗁 = 30, at internal and at external tangency.
* *Extremal configurations for Theorem 3.* (a) Parameters filling a box |b|,|z|,|a| ≤ 1 of the coordinates L_{D,θ} (D^{d+1} points, aligned phases): the inequality forces (d+1)p ≤ 2d, i.e. p ≤ p_c. (b) N points on a light ray: p ≤ (d+1)/2. (c) All spheres through one point: p ≤ 2−1/d. No contradiction for p < p_c, and (a) shows that p_c is the right limit.
* *d = 3, arbitrary coefficients.* The author does not claim it. Rightly so: for equal coefficients on a light ray the sums in Lemma M(i) are ≈ L²N for every dyadic V ≤ N, without decay.
* *Conditional statements.* The hypotheses (LS)_d and (RS)_d are formulated with ε-losses, which is weaker than what the cited manuscripts claim, and only these forms are used.

## 5. Comparison with constructor_A.md

The unconditional claims agree: Theorem U = Theorems 1 and 2, Theorem S = Theorem 3, Corollary W = Theorems 4 and 5, with the same ranges. The two proofs were written independently. They share the scheme of X. Lai's preprint and decoupling at the exponent 2(d+1)/(d−1). They differ in these points: B evaluates the masks at the parameter P and expands by Taylor's formula with the reproducing identity (5.8), A lets the masks act pointwise in (ω,t) and uses an exact L² isometry; B computes scalar products of spheres in bipolar coordinates, A by stationary phase on the sphere; B gets the gain for large radii from the density (κ > 0 in Theorem 8.2), A by interpolation with p = 1; B treats general q and so also the conditional full range. Exponents that were derived twice: ς = (d−1)/4 at q₁, E = λ^{2−p₁}, the numbers in the case d = 3.
B proves more: the conditional Theorems 1–5 in the full range, and Theorem 6. A has the transfer statement (one annulus and one exponent imply the characterization of all bounded radial multipliers for smaller p, every d ≥ 2), which is not in B.
**Recommendation:** use B's text as the main text for the sheets N157, N159, N160, N219, with F1 and F2 inserted.
