Curated by Paata Ivanisvili

# N149, target szego-all-weights: blind reconstruction no. 2 (Claims F and E)

Started 29 December 2026 (Pacific time). Read: the statements file `blind_statements_A.md`, the sheet N149, the three papers [I], [II], [III] named there. Not opened: constructor_A.md, working_notes_A.md, code_A/, any file EX/n149_*, Section 12 of targets/simon-one-critical-point/blind_reconstruction_A.md, Section (e) of INTEGRATION.md there.

## Status table (updated after every step)

| Claim | Status | Level |
|---|---|---|
| F (weight with a zero of multiplicity 4 at 2) | PROVED (Sections 1–8) | 1 |
| E, "if" part (four cases) and uniqueness of r | PROVED (Section 9; uses Claim F, [I, Thm 1(b)], [III, Thm 1.2]) | 1 |
| E, "only if" (a): several zeros, one interior zero of multiplicity ≥ 4 | PROVED (Steps 1–3, 4a, 4b, 4c; Sections 11–18, 20) | 1 |
| E, "only if" (b): an interior zero together with an end point | PROVED (Steps 1, 2, 4a–4c) | 1 |
| E, "only if" (c): end points ±2 with different multiplicities | PROVED (Step 1) | 1 |
| E: one end point, multiplicity 2 | belongs to the "if" part, r = 4 ([I, Thm 1(b)]) | 1 |
| E, "only if" (e): one end point, multiplicity 6, 8, … | PROVED (Step 5, own proof; also [III, Prop. 11.2]) | 1 |

## Overview (full proofs follow below, one lemma per section; Sections 0–20 are the proof, 21–23 are supplements that replace two citations and give one closed formula)

Notation of the statements file and of [III]. x = dj; H_A(x) is the two-sided sum-rule functional of [III, Section 2]; for A with a zero at 2cos θ the frequency θ is "critical". N_{b,r}(x) = ‖b(S)x‖_2² + ‖x‖_r^r.

**Claim F.** WLOG A = (2−y)^4, b = (z−1)^4. Two-sided estimate c·N_{b,6}(x) ≤ H_A(x) ≤ C·N_{b,6}(x) for small finitely supported x.
- Lower bound: (4−y²)^4 ≤ 625·A on [−3,3], so [III, Thm 1.5(b)] gives ‖x‖_6^6 and ‖(S²−1)^4x‖_2² . What is missing is the ℓ² norm of the part γ of x with frequencies near π. It comes from the quadratic part (A(−2) ≠ 0); the terms linear in γ are harmless because the cubic symbol vanishes to order 2 at (0,0,π) (positivity for constant coefficients + reflection symmetry).
- Upper bound: by [II, Lemma 5.2] only slow waves at frequency 0 matter; the symbol of H_s vanishes at (0,…,0) to order 12−2s. Proof with the Geronimus map and the exact identity p² = (1+q/2)² − m², m = ½(a+c) − b − ½b(c−a).

**Claim E, "only if".** Suppose r exists.
- (1) A(±2) = 0 ⇒ r = μ(±2)+2 (dj_j = (±1)^j (j+1)^{−s}, [I, Prop. 7.2]).
- (2) interior zero x_1 ⇒ r ≤ μ(x_1)+2 (Lemma 9: transfer matrices near x_1, [III, Lemma 4.6, Prop. 5.2]).
- (3) interior zero x_0 of multiplicity ≥ 4 ⇒ A(±2) = A(±(x_0²−2)) = 0 ([I, Theorem 2]).
- (4) interior zero of multiplicity 2k ≥ 4: by (1)–(3) μ(2) = μ(−2) = 2k_1 = r−2 ≤ 2k. (4a) k = k_1: gauge mechanism; (4b) k > k_1, θ_0 ∈ πℚ: periodic matrices with exactly one open gap at x_0; (4c) k > k_1, θ_0 ∉ πℚ: then k_1 = 1, and the pure wave (j+1)^{−1/4}cos θ_0 j has Λ_A < ∞ but dj ∉ ℓ^4.
- (5) all interior zeros double ⇒ all zeros double. (6) only end points: equal multiplicities, or one end point with multiplicity 2k; k ≥ 3 is excluded because slow waves t²u(tj) at 2 have H_A = t^{11}(A(−2)/2048·∫u'^4 + O(t)) from the other end point.

---

## 0. Conventions and the facts that are used

(Sx)_j = x_{j+1}, x̂(φ) = Σ_j x_j e^{iφj}, dm = dφ/2π; S has the symbol e^{−iφ}; the wave e^{−iθj} has the frequency θ. For real x on ℤ with x_{2n} > −2, J_x is the two-sided matrix with p_n = 1+x_{2n}/2, q_n = x_{2n+1}. Φ, c_A, L = deg Φ and t_k(J) = ⟨(Φ(J)−Φ(J_0))e_k,e_k⟩ − c_A log p_{k+1} are as in [III, Section 2.3]; H_A(x) = Σ_k t_k(J_x) for finitely supported x. W_A(φ) = 4 sin²φ·A(2cos φ). μ(y) is the multiplicity of y as a zero of A. C, c > 0 depend only on A and on what is named.

**(T1)** [III, Lemma 2.3] H_A(x) = ½∫W_A log|𝔞_x|² dm + Σ_i F_A(E_i) ≥ 0, E_i the eigenvalues of J_x outside [−2,2]; 𝔞_x, 𝔟_x do not depend on A, and |𝔞_x|² = 1+|𝔟_x|² on |z| = 1.

**(T2)** [III, Lemma 2.5] (a) If dj_j → 0, |dj_j| ≤ 1 for j ≥ 2n_0 and x^{(n)} = dj·1_{[2n_0,2n)}, then Λ_A(J) < ∞ ⟺ sup_n H_A(x^{(n)}) < ∞. (b) If J ∈ 𝒥, Λ_A(J) < ∞, Ã ≥ 0 on ℝ and Ã ≤ CA in a neighbourhood of [−2,2], then Λ_Ã(J) < ∞. (c) J ∈ 𝒥, Λ_A(J) < ∞ ⇒ dj_j → 0.

**(T3) Local terms and Taylor forms.** t_k is a fixed analytic function of the x_{2k+i}, |i| ≤ 2L+2. As H_A ≥ 0 = H_A(0), H_A has no linear part; so the linear parts of the t_k add up to 0. Let t̃_k be t_k minus its linear part. For ‖x‖_∞ ≤ 1: H_A(x) = Σ_k t̃_k, |t̃_k| ≤ C Σ_{|i|≤2L+2}|x_{2k+i}|². Hence H_A is defined, continuous and ≥ 0 on {x ∈ ℓ²(ℤ): ‖x‖_∞ ≤ 1}, and since only boundedly many terms change,

(0.1) |H_A(x) − H_A(x·1_{(−∞,2n)}) − H_A(x·1_{[2n,∞)})| ≤ C‖x‖_∞², so H_A(x·1_{(−∞,2n)}) ≤ H_A(x)+C.

Collecting the terms of degree s one gets forms H_s(x) = Σ_n Σ_{l∈F_s}(c_l+(−1)^n c'_l) Π_{i≤s} x_{n+l_i}, s ≥ 2, with

(0.2) |H_A(x) − Σ_{s=2}^M H_s(x)| ≤ C_M‖x‖_{M+1}^{M+1} (‖x‖_∞ ≤ 1), H_2(x) = ½∫A(2cos φ)|x̂|² dm [NPVY, Lemma 6.8].

H_s has two symmetric symbols: σ_s^0 = Σ c_l e^{−iΣφ_i l_i} on Π_0 = {Σφ_i ≡ 0 mod 2π} and σ_s^π = Σ c'_l e^{−iΣφ_i l_i} on Π_π = {Σφ_i ≡ π}; H_s(x) is the sum of the integrals of σ_s^0 Πx̂(φ_i) and σ_s^π Πx̂(φ_i) over these sets. The same letter denotes the symmetric multilinear form. By Hölder a form with any smooth symbol σ satisfies |T(y_1,…,y_s)| ≤ C_σ Π‖y_i‖_{r_i} if Σ1/r_i ≥ 1 ([III, (2.2)]).

**(T4)** [II, Lemma 5.2] H_A(x+ρ) ≤ 2H_A(x)+C‖ρ‖_2² for x, ρ ∈ ℓ²(ℤ) with ‖x‖_∞, ‖ρ‖_∞ ≤ δ_1.

**(T5)** [III, Lemma 2.6] For real finitely supported α, |α_n| < 1: H_A(Γ(α)) = ½∫W_A log(1+|𝔟|²) dm ≤ ½∫W_A|𝔟|² dm, 𝔟 = 𝔟(α), where Γ(α)_{2n} = 2(p_n−1), Γ(α)_{2n+1} = q_n, p_n² = (1−α_{2n−3})(1−α_{2n−2}²)(1+α_{2n−1}), q_n = (1−α_{2n−1})α_{2n} − (1+α_{2n−1})α_{2n−2}.

**(T6)** [III, Lemma 4.1, N = 1, θ_0 = 0] If g ∈ C_c^∞(ℝ) and α^t_n = t g(tn), then ∫|z−1|^{2r}|𝔟(α^t)|² dm ≤ C_r t^{2r+1} (0 < t ≤ t_0), r = 0,1,2,….

**(T7) Slowly varying waves** [III, Lemmas 4.2 and 4.3]. Let T be a symmetric form as in (T3) of degree s with the symbols σ^0, σ^π, let κ ∈ {0,π}^s, y_1,…,y_s ∈ C_c^∞(ℝ) and Y_i(j) = e^{−iκ_i j}y_i(tj) (so κ_i = π gives (−1)^j y_i(tj)). Let σ_κ be σ^0 if Σκ_i ≡ 0 and σ^π if Σκ_i ≡ π, and let σ_{κ,d}(ξ) be the homogeneous part of degree d of the Taylor series of σ_κ(κ+ξ) on Π = {ξ ∈ ℝ^s: Σξ_i = 0}. Then for every d_0, as t → 0,

(0.3) T(Y_1,…,Y_s) = Σ_{d=0}^{d_0} t^{d−1}ℬ_{κ,d}(y_1,…,y_s) + O(t^{d_0}), ℬ_{κ,d}(y) = (2π)^{1−s}∫_Π σ_{κ,d}(ξ)Πŷ_i(ξ_i) dξ,

and ℬ_{κ,d}(y) is an integral over ℝ of a linear combination of products Πy_i^{(γ_i)}, |γ| = d. (Poisson summation and Taylor expansion of y_i(X+tl); the terms of T with the other parity factor are O(t^K) for every K.) The error is uniform if the y_i depend smoothly on a parameter in a compact set and have their supports in one compact set.
 (T7') If κ = (0,…,0) and ℬ_{κ,d}(u,…,u) = 0 for all real u ∈ C_c^∞(ℝ), then σ_{κ,d} = 0. (Polarize; by linearity ℬ_{κ,d}(y_1,…,y_s) = 0 for complex y_i. For y_i(X) = χ(δX)e^{−iξ_i^0X}, 0 ≤ χ ∈ C_c^∞, χ ≢ 0, ξ^0 ∈ Π, this number is σ_{κ,d}(ξ^0)δ^{−1}∫χ^s + O(1) as δ → 0.)
 (T7'') On Π every monomial ξ^γ with |γ| = d ≥ 1 is a linear combination of monomials ξ^{γ'} with |γ'| = d and all γ'_i ≤ ⌈d/2⌉.

**(T8) Interpolation.** If β ∈ ℓ²(ℤ) and β̂ is supported in |φ| ≤ 1, let ∂^iβ be the sequence with the Fourier transform φ^iβ̂(φ), and 𝒩(β) = ‖∂^4β‖_2² + ‖β‖_6^6. Then

(0.4) ‖∂^iβ‖_{p_i} ≤ C𝒩(β)^{1/p_i}, 1/p_i = (2+i)/12, 0 ≤ i ≤ 4 (p_0,…,p_4 = 6, 4, 3, 12/5, 2).

Proof. Let u(X) = ∫β̂(φ)e^{−iφX}dm, so u(n) = β_n and |u^{(i)}(n)| = |(∂^iβ)_n|. Let K be a Schwartz function with K̂ = 1 on [−1,1], supp K̂ ⊂ (−π,π). Then v = v∗K and v(X) = Σ_n v(n)K(X−n) for v = u^{(i)}, so the norms ‖v‖_{L^p(ℝ)} and ‖v|_ℤ‖_{ℓ^p} are comparable, 1 ≤ p ≤ ∞. The Gagliardo–Nirenberg inequality ‖u^{(i)}‖_{p_i} ≤ C‖u‖_6^{1−i/4}‖u^{(4)}‖_2^{i/4} (L. Nirenberg, Ann. Scuola Norm. Sup. Pisa 13 (1959); here (1−i/4)/6+(i/4)/2 = 1/p_i) gives (0.4). ∎

**(T9) Zakharov–Shabat system** [III, (4.7), Lemma 4.6 for N = 1, and Proposition 5.2]. For q ∈ C_c^∞(ℝ;ℂ) let (b,a) solve b' = −q e^{iξX}a, a' = −q̄ e^{−iξX}b, (b,a) = (0,1) for large X, and let a(ξ;q) be the value of a near −∞. Then |a(ξ;q)| ≥ 1, and for every integer k ≥ 1 there is c_k > 0 with

(0.5) ∫_ℝ ξ^{2k} log|a(ξ;q)|² dξ ≥ c_k(‖q^{(k)}‖_2² + ‖q‖_{2k+2}^{2k+2}) for all q ∈ C_c^∞(ℝ;ℂ).

Moreover |a(ξ;q)| does not change if q is multiplied by a constant of modulus 1 (replace b by a multiple), and |a(−ξ;q̄)| = |a(ξ;q)| (complex conjugation of the system).

---

## 1. Lemma 1 (periodic matrices: edges and gaps as coordinates)

Let N ≥ 1, let 𝒫_N be the space of the real sequences with x_{j+2N} = x_j (dimension 2N), |x| = max|x_j|, θ_h = πh/N, x_h = 2cos θ_h. Write x_j = Σ_{h∈ℤ/2N} ĉ_h e^{iθ_h j}, ĉ_{−h} = conj ĉ_h. For small x ∈ 𝒫_N the matrix J_x is N-periodic.

**Lemma 1.** There are a ball B = {x ∈ 𝒫_N: |x| < δ_N} and real-analytic functions E_±, c_h: B → ℝ and G_h: B → ℂ (1 ≤ h ≤ N−1) such that
(a) spec J_x = [E_−,E_+] ∖ ⋃_h (c_h−|G_h|, c_h+|G_h|), with E_±(0) = ±2, c_h(0) = x_h, G_h(0) = 0. Let M_x(y) be the transfer matrix over a period (det M_x = 1) and Δ_x = tr M_x. For y ∈ [−3,3]: |Δ_x(y)| ≤ 2 if y ∈ spec J_x; 0 < |Δ_x(y)|−2 ≤ C|G_h|² on (c_h−|G_h|, c_h+|G_h|); 0 < |Δ_x(y)|−2 ≤ C|y−E_±| on the part of [−3,3] beyond E_±.
(b) E_+ = 2+2ĉ_0+O(|x|²), E_− = −2−2ĉ_N+O(|x|²), G_h = 2e^{iθ_h}ĉ_h+O(|x|²), c_h = x_h+O(|x|). So (E_+,E_−,G_1,…,G_{N−1}) is a real-analytic coordinate system of 𝒫_N at 0.
(c) G_h(S²x) = e^{2iθ_h}G_h(x). So a monomial Πĉ_{h_i} occurs in the Taylor series of G_h only if Σ_i 2θ_{h_i} ≡ 2θ_h (mod 2π).

*Proof.* For ε = ±1 let 𝒱_ε = {u: u_{n+N} = εu_n} with ⟨u,v⟩ = N^{−1}Σ_{n=1}^N u_n v̄_n. J_x acts on 𝒱_ε as a self-adjoint operator. y is an eigenvalue iff ε is an eigenvalue of M_x(y), that is, 0 = det(M_x(y)−ε) = 2−εΔ_x(y). Both sides of

(1.1) det(y − J_x|_{𝒱_ε}) = (p_1⋯p_N)(Δ_x(y) − 2ε)

are monic polynomials of degree N in y with the same zeros; so (1.1) holds if the eigenvalues are simple, and by continuity always. As usual spec J_x = {|Δ_x| ≤ 2}. For x = 0: Δ_0(2cos φ) = 2cos Nφ, and the eigenvalues are the x_h, h ∈ {0,…,N}, on 𝒱_ε with ε = (−1)^h; x_0 = 2 and x_N = −2 are simple, the others double with the orthonormal eigenvectors e_± = (e^{±iθ_h n})_n. So for small x there is one eigenvalue E_± near ±2 and there are exactly two eigenvalues near x_h, 1 ≤ h ≤ N−1, and these are all.

*c_h and G_h.* Fix 1 ≤ h ≤ N−1, ε = (−1)^h. Let P(x) be the Riesz projection of J_x|_{𝒱_ε} for the eigenvalues near x_h, P_0 = P(0), and V(x) = P(x)(P_0P(x)P_0|_{Ran P_0})^{−1/2}: Ran P_0 → Ran P(x). V is unitary and analytic in x. Let 𝖬 = V*J_xV, a self-adjoint operator on span(e_+,e_−). J_x, P, V commute with the complex conjugation, which exchanges e_+ and e_−. So the diagonal entries of 𝖬 are complex conjugate to each other; as they are real, they are equal: 𝖬 has the diagonal entries c_h and the off-diagonal entries G_h = ⟨𝖬e_−,e_+⟩, conj G_h. The two eigenvalues are c_h ± |G_h|.

*(a)* By (1.1) near x_h: Δ_x(y)−2ε = (y−c_h−|G_h|)(y−c_h+|G_h|)Q(y) with Q bounded and |Q| bounded below, and εQ < 0, because this is so for x = 0 (εΔ_0 has a maximum with the value 2 at x_h). So εΔ_x > 2 exactly in the interval (c_h−|G_h|, c_h+|G_h|), and |Δ_x|−2 ≤ C|G_h|² there. In the same way Δ_x−2 = (y−E_+)Q_+(y), Q_+ > 0, near 2, and (−1)^NΔ_x−2 = (E_−−y)Q_−(y), Q_− > 0, near −2. At the other points of [−3,3] |Δ_x|−2 has the same sign as for x = 0.

*(b)* For the wave x_j = ζ^j and u_n = η^n, |ζ| = |η| = 1, one computes ½x_{2n}u_{n−1}+x_{2n+1}u_n+½x_{2n+2}u_{n+1}, that is,

(1.2) ((J_x−J_0)u)_n = ζ(1+Re(ζη))(ζ²η)^n.

Since P'(0) is off-diagonal with respect to P_0, V(x) = I+(1−P_0)O(|x|)P_0+O(|x|²), and so 𝖬 = x_h+P_0(J_x−J_0)P_0+O(|x|²). Thus G_h = ⟨(J_x−J_0)e_−,e_+⟩+O(|x|²). By (1.2) with η = e^{−iθ_h} the wave ζ = e^{iθ_{h'}} contributes only if ζ² = e^{2iθ_h}, that is, ζ = ±e^{iθ_h}. For ζ = −e^{iθ_h} we have 1+Re(ζη) = 0, and for ζ = e^{iθ_h} the contribution is 2e^{iθ_h}ĉ_h. For E_± the eigenvector for x = 0 is η^n with η = ±1; first order perturbation theory and (1.2) give the derivatives 2ĉ_0 (from ζ = 1, η = 1) and −2ĉ_N (from ζ = η = −1), and 0 for ζ = −η. The linear map x ↦ (ĉ_0, ĉ_N, ĉ_1,…,ĉ_{N−1}) is an isomorphism 𝒫_N → ℝ²×ℂ^{N−1}; the inverse function theorem gives the last claim.

*(c)* Let (τu)_n = u_{n+1}. Then τJ_xτ^{−1} = J_{S²x}, and τ is unitary on 𝒱_ε with τe_± = e^{±iθ_h}e_±. Hence P, V, 𝖬 at S²x are conjugate by τ to those at x, and
G_h(S²x) = ⟨τ𝖬(x)τ^{−1}e_−,e_+⟩ = ⟨𝖬(x)τ^{−1}e_−,τ^{−1}e_+⟩ = e^{iθ_h}·e^{iθ_h}G_h(x).
The coefficient ĉ_{h'} of S²x is e^{2iθ_{h'}}ĉ_{h'}(x). Compare coefficients. ∎

## 2. Lemma 2 (periodic matrices: energy)

For x ∈ B let e_A(x) = Σ_{k=1}^N t̃_k(J_x), the energy per period; it is real-analytic in x.

**Lemma 2.** (a) |H_A(x·1_{[0,2NR)}) − R·e_A(x)| ≤ C|x|² for all R ≥ 1, C = C(A,N). So e_A(x) = lim_R R^{−1}H_A(x·1_{[0,2NR)}) ≥ 0.
(b) e_A(x) ≤ C{Σ_h |G_h|² max_{|y−c_h|≤|G_h|}A(y) + |E_+−2|^{μ(2)+3/2} + |E_−+2|^{μ(−2)+3/2}}.

*Proof.* (a) For L+2 ≤ k ≤ NR−L−2 the terms t̃_k of x·1_{[0,2NR)} and of x agree, t̃_{k+N}(J_x) = t̃_k(J_x), and the other non-zero terms are bounded in number and at most C|x|².

(b) Let x_R = x·1_{[0,2NR)}. We estimate the two parts of (T1) for x_R, divide by R and let R → ∞.

*Eigenvalues.* Let K be the compression of J_x to the sites 0,…,NR−1. Then J_{x_R} is the direct sum of K and of two free half-line matrices, plus two coupling terms, each of which has one positive and one negative eigenvalue. By the min–max principle J_{x_R} has in (E,∞), E ≥ 2, at most two eigenvalues more than K. The eigenvalues of K are at most E_+, and there are at most NR of them. All eigenvalues are in [−3,3]. The same holds on the left. As F_A(±(2+r)) ≤ Cr^{μ(±2)+3/2} for 0 ≤ r ≤ 1,
Σ_iF_A(E_i) ≤ C + (NR+2)·C(|E_+−2|^{μ(2)+3/2}+|E_−+2|^{μ(−2)+3/2}).

*Integral.* Let y = 2cos φ, sin φ ≠ 0. The solution u with u_n = e^{iφn} to the right of the perturbation is carried to the left by the inverse of a product A_1M_x(y)^{R}A_2 of 2×2 matrices, with A_1, A_2 bounded and with determinants bounded below. As det M_x = 1, |𝔞_{x_R}(e^{iφ})| ≤ C|sin φ|^{−1}‖M_x(y)^R‖. So 0 ≤ R^{−1}log|𝔞_{x_R}| ≤ C+|log|sin φ||, and limsup_R R^{−1}log|𝔞_{x_R}| ≤ log ϱ(M_x(y)), ϱ = spectral radius. By dominated convergence

(2.1) limsup_R R^{−1}·½∫W_A log|𝔞_{x_R}|²dm ≤ ∫W_A(φ) log ϱ(M_x(2cos φ)) dm = (1/π)∫_{−2}^2 A(y)√(4−y²) log ϱ(M_x(y)) dy.

Here log ϱ(M_x) = 0 if |Δ_x| ≤ 2, and log ϱ(M_x) = arcosh(|Δ_x|/2) ≤ (|Δ_x|−2)^{1/2} otherwise. By Lemma 1(a) the gap at x_h contributes at most C·2|G_h|·|G_h|·max A. If E_+ < 2, then on (E_+,2] the integrand is at most C(2−E_+)^{μ(2)+1/2}(2−E_+)^{1/2}, and the contribution is at most C(2−E_+)^{μ(2)+2}. The same at −2. ∎

## 3. Lemma 3 (the cubic symbol at (0,0,π))

**Lemma 3.** Let μ(2) ≥ 4 and A(−2) > 0. Then σ_3^π, as a function on Π_π = {φ_1+φ_2+φ_3 ≡ π}, vanishes at (0,0,π) to the order at least 2.

*Proof.* *(i) There are no terms of odd degree.* Let x̃_j = x_{2−j} and (𝖱u)_n = u_{−n}. Then 𝖱J_x𝖱 = J_{x̃} (p̃_n = p_{1−n}, q̃_n = q_{−n}). For finitely supported x, H_A(x) = tr(Φ(J_x)−Φ(J_0)) − c_AΣ log p_k, so H_A(x̃) = H_A(x) and H_s(x̃) = H_s(x) for all s. The Fourier transform of x̃ is e^{2iφ}x̂(−φ). Hence H_3 has on Π_π also the symbol σ_3^π(−φ)e^{−2i(φ_1+φ_2+φ_3)} = σ_3^π(−φ), and by uniqueness of the symbol σ_3^π(−φ) = σ_3^π(φ). As −(0,0,π) ≡ (0,0,π), the Taylor series of σ_3^π at (0,0,π) contains only terms of even degree.

*(ii) σ := σ_3^π(0,0,π) = 0.* We use Lemmas 1 and 2 for N = 1. Let x_j = λ+(−1)^jκ, so p = 1+(λ+κ)/2, q = λ−κ, E_+ = q+2p = 2+2λ, E_− = q−2p = −2−2κ, and e(λ,κ) := e_A(x) is analytic near (0,0) and ≥ 0. By Lemma 2(a) the homogeneous part of degree s of e is lim_R R^{−1}H_s(x·1_{[0,2R)}). For s = 2 this is A(2)λ²+A(−2)κ² = A(−2)κ². For s = 3 the coefficient of λ²κ is twice the mean value over n of Σ_l(c_l+(−1)^nc'_l)Σ_i(−1)^{n+l_i}, that is, 2Σ_l c'_lΣ_i(−1)^{l_i} = 6σ. Next, by Lemma 2(b), 0 ≤ e(λ,0) ≤ C|2λ|^{μ(2)+3/2} ≤ C|λ|^{11/2}, because E_− = −2 for κ = 0. As e(λ,0) is analytic, e(λ,0) = O(λ^6). All other monomials of e contain κ² λ, κ³, κλ³ or a multiple of these. So for fixed ϵ ∈ ℝ and λ → 0
0 ≤ e(λ, ϵλ²) = λ^4(A(−2)ϵ²+6σϵ)+O(|λ|^5).
Hence A(−2)ϵ²+6σϵ ≥ 0 for all real ϵ, and σ = 0. ∎

## 4. Lemma 4 (the Geronimus image of a slow wave)

For g ∈ C_c^∞(ℝ;ℝ) let ℳ(g) = 2(g'−g²), and let α^t_n = t g(tn), 0 < t ≤ t_0.

**Lemma 4.** (a) Γ(α^t)_j = t²u^t(tj)+t^6(−1)^jw^t(tj), where u^t(X), w^t(X) are real, smooth in (t,X) ∈ [0,t_0]×ℝ, with supports (in X) in one compact set, and u^0 = ℳ(g), w^0 = −(1/32)((u^0)')².
(b) If μ(2) = 2k ≥ 2, then 0 ≤ H_A(Γ(α^t)) ≤ C t^{4k+3}.
(c) If a polynomial Q(v_0,…,v_l) satisfies Q(u,u',…,u^{(l)}) = 0 for all u = ℳ(g), then Q = 0. If 𝓔(u) = ∫P(u,u',…,u^{(l)})dX with a polynomial P all of whose monomials have degree ≥ 2, and if 𝓔(ℳ(g)) = 0 for all g, then 𝓔(u) = 0 for all u ∈ C_c^∞(ℝ;ℝ).

*Proof.* (a) Fix j and put a = α_{j−3}, b = α_{j−2}, c = α_{j−1}, q = (1−b)c−(1+b)a, m = ½(a+c)−b−½b(c−a). By (T5) Γ(α)_j = q for odd j, and Γ(α)_j = 2(p−1), p² = (1−a)(1−b²)(1+c), for even j. Expanding both sides one checks the identity

(4.1) (1−a)(1−b²)(1+c) = (1+½q)² − m².

[With D = c−a, Σ = a+c the left side is (1+D−¼(Σ²−D²))(1−b²), and the right side is (1+½D−½bΣ)²−(½Σ−b−½bD)².] So for even j Γ(α)_j = 2((1+½q)²−m²)^{1/2}−2 = q−m²ϱ with an analytic function ϱ of (a,b,c), ϱ(0) = 1. Hence for all j

(4.2) Γ(α)_j = q − ½m²ϱ − ½(−1)^jm²ϱ.

Now let α = α^t, X = tj: a = tg(X−3t), b = tg(X−2t), c = tg(X−t). By Taylor's formula c−a = 2t²g'+O(t³), b(a+c) = 2t²g²+O(t³), ½(a+c)−b = ½t³g''+O(t^4), ½b(c−a) = t³gg'+O(t^4), all at X. So q = t²q̃(t,X), m = t³m̃(t,X) with smooth q̃, m̃, q̃(0,·) = 2(g'−g²) = u^0 and m̃(0,·) = ½g''−gg' = ¼(u^0)'. Take u^t = q̃−½t^4m̃²ϱ and w^t = −½m̃²ϱ.

(b) We have sin²φ ≤ |z−1|² and A(2cos φ) ≤ C(2−2cos φ)^{2k} = C|z−1|^{4k} for z = e^{iφ}. So W_A ≤ C|z−1|^{4k+2}, and (T5), (T6) with r = 2k+1 give 0 ≤ H_A(Γ(α^t)) ≤ C∫|z−1|^{4k+2}|𝔟(α^t)|²dm ≤ Ct^{4k+3}.

(c) Given real numbers v_0,…,v_l there is g ∈ C_c^∞(ℝ;ℝ) with (ℳ(g))^{(i)}(0) = v_i, 0 ≤ i ≤ l: put g(0) = 0 and determine 2g^{(i+1)}(0) = v_i+2(g²)^{(i)}(0) successively; the right side contains only g^{(i')}(0), i' ≤ i. This gives the first claim. For the second one let 𝒢(u) = Σ_i(−d/dX)^i(∂P/∂u^{(i)}) be the Euler–Lagrange expression, a polynomial in u,u',… without constant term, so that (d/dε)𝓔(u+εv)|_{ε=0} = ∫𝒢(u)v dX. Differentiate 𝓔(ℳ(g+εη)) = 0 at ε = 0: with G := 𝒢(ℳ(g)) ∈ C_c^∞ we get ∫G·2(η'−2gη)dX = 0 for all real η ∈ C_c^∞, that is, G'+2gG = 0. A solution with compact support is 0. So 𝒢(ℳ(g)) = 0 for all g, and 𝒢 = 0 by the first claim. Hence 𝓔(u) = ∫_0^1(d/dτ)𝓔(τu)dτ = 0. ∎

## 5. Lemma 5 (orders of vanishing at (0,…,0))

**Lemma 5.** Let μ(2) = 2k ≥ 4 and A(−2) > 0. For 2 ≤ s ≤ 5 the symbol σ_s^0 of H_s vanishes at (0,…,0) ∈ Π_0 to the order at least 12−2s.

*Proof.* Let o_s ∈ {0,1,…,∞} be the order of vanishing and w = min_{2≤s≤5}(2s+o_s). Suppose that w ≤ 11. For u ∈ C_c^∞(ℝ;ℝ) put E_0(u) = Σ_{2≤s≤5, 2s+o_s=w} ℬ^{(s)}(u), ℬ^{(s)}(u) = ℬ_{(0,…,0),o_s}(u,…,u) for T = H_s in (0.3).

*Step 1. Let x^t_j = t²u^t(tj)+t^6(−1)^jw^t(tj), where u^t, w^t are smooth in (t,X) ∈ [0,t_0]×ℝ with supports in one compact set. Then H_A(x^t) = t^{w−1}(E_0(u^0)+O(t)).* We use (0.2) with M = 6; the remainder is at most C‖x^t‖_7^7 ≤ Ct^{14−1}. We insert x^t into H_s, 2 ≤ s ≤ 6, and expand. A term with n_1 factors t^6(−1)^jw^t and s−n_1 factors t²u^t is by (0.3) of the size O(t^{6n_1+2(s−n_1)−1+d}), if the symbol vanishes at the corresponding point κ to the order d.
– n_1 ≥ 2: the exponent is at least 12+2(s−2)−1 ≥ 11.
– n_1 = 1, s = 2: κ = (0,π) ∈ Π_π, and σ_2^π = 0 by (0.2). The term is O(t^K) for every K.
– n_1 = 1, s = 3: κ = (0,0,π) ∈ Π_π and d ≥ 2 by Lemma 3. The exponent is at least 6+4−1+2 = 11.
– n_1 = 1, s ≥ 4: the exponent is at least 6+6−1 = 11.
– n_1 = 0, s = 6: the exponent is at least 11.
– n_1 = 0, s ≤ 5: κ = (0,…,0) ∈ Π_0, and the term is t^{2s−1+o_s}(ℬ^{(s)}(u^0)+O(t)); this is O(t^w) if 2s+o_s > w.
Since w ≤ 11, all terms with an exponent ≥ 11 are O(t^w). This proves Step 1.

*Step 2.* By Lemma 4(a) Step 1 applies to x^t = Γ(α^t), and by Lemma 4(b) H_A(x^t) = O(t^{4k+3}) = O(t^{11}). As w−1 ≤ 10, E_0(ℳ(g)) = 0 for all g ∈ C_c^∞(ℝ;ℝ). By (T7) E_0 is a functional as in Lemma 4(c), so E_0(u) = 0 for all u. The summands ℬ^{(s)}(u) are homogeneous in u of the different degrees s. So each of them vanishes identically, and by (T7') the homogeneous part of degree o_s of σ_s^0 at (0,…,0) is 0. This contradicts the definition of o_s. ∎

## 6. Lemma 6 (upper bound for sequences with low frequencies)

**Lemma 6.** Let μ(2) = 4 and A(−2) > 0. There is C such that for every real β ∈ ℓ²(ℤ) with ‖β‖_∞ ≤ 1 whose Fourier transform is supported in |φ| ≤ 1/10: 0 ≤ H_A(β) ≤ C𝒩(β), 𝒩(β) = ‖∂^4β‖_2²+‖β‖_6^6.

*Proof.* By (0.2) (extended to ℓ² by continuity) H_A(β) ≤ Σ_{s=2}^6|H_s(β)|+C‖β‖_7^7, and ‖β‖_7^7 ≤ ‖β‖_6^6. H_2(β) = ½∫A(2cos φ)|β̂|²dm ≤ C∫φ^8|β̂|²dm = C‖∂^4β‖_2². Let 3 ≤ s ≤ 6 and d = 12−2s ∈ {6,4,2,0}. The frequencies in H_s(β) satisfy |Σφ_i| ≤ 6/10 < π; so Π_π does not occur, and on Π_0 we have Σφ_i = 0. By Lemma 5 and Taylor's formula σ_s^0(φ) = Σ_{|γ|=d}φ^γσ_γ(φ) for φ ∈ Π, |φ_i| ≤ 1/10, with smooth σ_γ, and by (T7'') we may assume γ_i ≤ ⌈d/2⌉ ≤ 3 (for s = 6 there is nothing to do). After multiplication of σ_γ by a cut-off function, H_s(β) is a finite sum of terms T_γ(∂^{γ_1}β,…,∂^{γ_s}β) with forms T_γ with smooth symbols. With p_i as in (0.4), Σ_i1/p_{γ_i} = (2s+d)/12 = 1. So by Hölder and (0.4) each term is at most CΠ_i‖∂^{γ_i}β‖_{p_{γ_i}} ≤ CΠ_i𝒩(β)^{1/p_{γ_i}} = C𝒩(β). ∎

## 7. Proposition 7 (two-sided estimate)

**Proposition 7.** Let A = (2−y)^4 and N(x) = ‖(S−1)^4x‖_2²+‖x‖_6^6. There are δ, c, C > 0 with cN(x) ≤ H_A(x) ≤ CN(x) for all finitely supported real x with ‖x‖_∞ ≤ δ.

*Proof.* Fix δ_0 = 1/40 and an even χ ∈ C_c^∞(ℝ), 0 ≤ χ ≤ 1, χ = 1 on [−1,1], χ = 0 outside [−2,2]. Let β̂(φ) = χ(φ/δ_0)x̂(φ) for |φ| ≤ π and γ = x−β. β and γ are real, ‖β‖_r+‖γ‖_r ≤ C‖x‖_r for 1 ≤ r ≤ ∞, β̂ is supported in |φ| ≤ 1/20, γ̂ = 0 for |φ| ≤ δ_0. (δ_0 is a fixed number; δ is chosen at the end.) Let 𝒩 = 𝒩(β).

*Upper bound.* |e^{−iφ}−1| ≥ c|φ|, so 𝒩+‖γ‖_2² ≤ CN(x). By (T4) and Lemma 6 H_A(x) ≤ 2H_A(β)+C‖γ‖_2² ≤ C𝒩+C‖γ‖_2² ≤ CN(x), if ‖x‖_∞ is small.

*Lower bound, step 1.* Let A_1 = (4−y²)^4. On [−3,3] A_1 ≤ 625A. If ‖x‖_∞ is small, then spec J_x ⊂ [−3,3], and since 𝔞_x and the E_i in (T1) do not depend on the weight, H_{A_1}(x) ≤ 625H_A(x). By [III, Theorem 1.5(b)] with m = 2, H_{A_1}(x) ≥ c(‖(S²−1)^4x‖_2²+‖x‖_6^6) for small ‖x‖_∞. On the support of β̂ |e^{−2iφ}−1| ≥ c|φ|. Hence

(7.1) ‖x‖_6^6+𝒩 ≤ C_1H_A(x).

*Step 2: ‖γ‖_2² ≤ C H_A(x).* We insert x = β+γ in (0.2), M = 6.
– *Degree 2.* β̂·conj γ̂ = χ(1−χ)|x̂|² ≥ 0 and A(2cos φ) ≥ c_2 > 0 on supp γ̂, so H_2(x) ≥ H_2(β)+H_2(γ) ≥ H_2(β)+½c_2‖γ‖_2².
– *Terms without γ.* H_2(β)+Σ_{s=3}^6H_s(β) ≥ H_A(β)−C‖β‖_7^7 ≥ −C‖x‖_6^6, because H_A(β) ≥ 0.
– *Terms of degree 3 ≤ s ≤ 6 with at least two factors γ* are at most C‖γ‖_2²‖x‖_∞^{s−2} ≤ C‖x‖_∞‖γ‖_2².
– *Terms of degree 3 ≤ s ≤ 6 with exactly one factor γ.* They are at most C‖γ‖_2𝒩^{1/2}. To see this, consider first Π_0. Split β = β^{lo}+β^{hi} with the multipliers χ(4sφ/δ_0), 1−χ(4sφ/δ_0). If all s−1 factors are β^{lo}, their frequencies have the sum at most (s−1)δ_0/(2s) < δ_0 in modulus; then the frequency of γ is in |φ| < δ_0, where γ̂ = 0, and the term vanishes. Otherwise there is a factor with ‖β^{hi}‖_2 ≤ C‖∂^4β‖_2, and the term is at most C‖γ‖_2‖∂^4β‖_2‖x‖_∞^{s−2}. Now consider Π_π; the frequency of γ is then within 1/4 of π. For s = 3 Lemma 3 and Taylor's formula in the coordinates (φ_1,φ_2) (the frequencies of the two factors β) give σ_3^π = φ_1²g_1+φ_1φ_2g_2+φ_2²g_3 with smooth g_i for |φ_1|,|φ_2| ≤ 1/20. So by Hölder and (0.4) the term is at most C‖γ‖_2(‖∂²β‖_3‖β‖_6+‖∂β‖_4²) ≤ C‖γ‖_2𝒩^{1/2}. For s ≥ 4 it is at most C‖γ‖_2‖β‖_{2(s−1)}^{s−1} ≤ C‖γ‖_2‖β‖_∞^{s−4}‖β‖_6³ ≤ C‖γ‖_2𝒩^{1/2}.

With (0.2), ‖x‖_7^7 ≤ ‖x‖_6^6 and 2ab ≤ εa²+b²/ε we get
H_A(x) ≥ (¼c_2−C‖x‖_∞)‖γ‖_2² − C(‖x‖_6^6+𝒩).
Choose δ with Cδ ≤ c_2/8. Then (7.1) gives ‖γ‖_2² ≤ C H_A(x).

*Step 3.* ‖(S−1)^4x‖_2² ≤ 2‖(S−1)^4β‖_2²+2‖(S−1)^4γ‖_2² ≤ C(𝒩+‖γ‖_2²). With (7.1) and Step 2, N(x) ≤ C H_A(x). ∎

## 8. Proof of Claim F

Let 2 be the only zero of A in [−2,2], with multiplicity 4. Then A = (2−y)^4A_*(y) with a polynomial A_* that is > 0 on [−2,2]. So A and (2−y)^4 are comparable in a neighbourhood of [−2,2], and by (T2)(b), used twice, Λ_A(J) < ∞ ⟺ Λ_{(2−y)^4}(J) < ∞ for J ∈ 𝒥. Let A = (2−y)^4 and let N, δ ≤ 1 be as in Proposition 7.

"⇒": Let Λ_A(J) < ∞. By (T2)(c) dj_j → 0. Choose n_0 with |dj_j| ≤ δ for j ≥ 2n_0, and x^{(n)} as in (T2)(a). Then sup_nH_A(x^{(n)}) < ∞, and sup_nN(x^{(n)}) < ∞ by Proposition 7. So Σ_{2n_0≤j<2n}|dj_j|^6 is bounded in n. For 2n_0 ≤ j < 2n−4 the entries of (S−1)^4x^{(n)} and (S−1)^4dj agree, so Σ|((S−1)^4dj)_j|² over these j is bounded in n. Let n → ∞: dj ∈ ℓ^6 and (S−1)^4dj ∈ ℓ².

"⇐": Let dj ∈ ℓ^6 and (S−1)^4dj ∈ ℓ². Then dj_j → 0; choose n_0 as before. All but at most 8 entries of (S−1)^4x^{(n)} are 0 or entries of (S−1)^4dj, and the exceptional ones are at most 16δ. So N(x^{(n)}) is bounded in n, H_A(x^{(n)}) is bounded by Proposition 7, and Λ_A(J) < ∞ by (T2)(a). ∎

For this A we have A(2cos φ) = |(e^{iφ}−1)^4|²A_*(2cos φ), so (r2) is the condition (S−1)^4dj ∈ ℓ², and Claim F says "(r2) and dj ∈ ℓ^6". **Claim F is proved (level 1).**

*Reflection.* Let J' have the coefficients p_n, −q_n. Then J' = −UJU^{−1}, U = diag((−1)^n), so Λ_{A(−y)}(J') = Λ_A(J), dj'_j = (−1)^jdj_j, and (r2) for A(−y), J' is (r2) for A, J (the polynomial for A(−y) is ±b(−z)). So every statement about the end point 2 has a counterpart for −2; in particular, if −2 is the only zero of A in [−2,2], with multiplicity 4, then Λ_A(J) < ∞ ⟺ (S+1)^4dj ∈ ℓ² and dj ∈ ℓ^6.

---

# Claim E

b(z) = Π_{t∈[−2,2], A(t)=0}(z²−tz+1)^{μ(t)/2}; so b has zeros of order μ(2cos θ)/2 at e^{±iθ} (0 < θ < π), of order μ(±2) at ±1, and no other zeros. A(2cos φ) = |b(e^{iφ})|²A_*(2cos φ) with A_* > 0 on [−2,2]. All real zeros of A ≥ 0 have even multiplicity. We say that *r is an exponent for A* if r ∈ (0,∞) and Λ_A(J) < ∞ ⟺ "(r2) and dj ∈ ℓ^r" for all J ∈ 𝒥. N_{b,r}(x) = ‖b(S)x‖_2²+‖x‖_r^r (‖x‖_r^r = Σ|x_j|^r also for r < 1).

## 9. The "if" part, and which r is possible

(i) *A has no zeros in [−2,2].* Then b = 1 and A ≥ c > 0 in a neighbourhood of [−2,2]. By (0.2) H_2(x) ≥ c‖x‖_2², |H_A(x)−H_2(x)| ≤ C‖x‖_3^3 ≤ C‖x‖_∞‖x‖_2², H_2(x) ≤ C‖x‖_2². So H_A(x) and ‖x‖_2² are comparable for small ‖x‖_∞, and as in Section 8 (with (T2)) Λ_A(J) < ∞ ⟺ dj ∈ ℓ², which is (r2). So r = 2 (and every r ≥ 2) is an exponent. (For A = 1 this is the theorem of Killip and Simon.)
(ii) *All zeros in [−2,2] are double, and there is at least one:* r = 4 is an exponent by [I, Theorem 1(b)].
(iii) *The zeros in [−2,2] are exactly 2 and −2, both of multiplicity 2k:* r = 2k+2 is an exponent by [III, Theorem 1.2].
(iv) *The only zero in [−2,2] is 2, or it is −2, with multiplicity 4:* r = 6 is an exponent by Claim F and the reflection in Section 8.

*Uniqueness.* Let A have a zero 2cos θ, θ ∈ [0,π]. For 0 < s ≤ 1 let J^{θ,s} be the matrix with dj_j = ½(j+1)^{−s}cos θj for j ≥ 1. Then b(e^{±iθ}) = 0, so (b(S)dj)_j = O(j^{−s−1}) and (r2) holds; and dj ∈ ℓ^ρ ⟺ sρ > 1, because |cos θj|^ρ has a positive mean value. Let r > 1 be an exponent and let r̃ ∈ (0,∞), r̃ ≠ r. If r̃ < r, take s ∈ (1/r, min(1,1/r̃)]: dj ∈ ℓ^r, dj ∉ ℓ^{r̃}. If r̃ > r, take s ∈ (1/r̃, 1/r]: dj ∉ ℓ^r, dj ∈ ℓ^{r̃}. In both cases one of the two conditions "(r2) and dj ∈ ℓ^r", "(r2) and dj ∈ ℓ^{r̃}" holds and the other one fails. So r̃ is not an exponent. In (ii)–(iv) this shows that the only exponent is the common multiplicity plus 2.

## 10. Lemma 8 (from finite sequences to J)

**Lemma 8.** Let r ∈ (0,∞).
(a) Suppose that for every K ≥ 1 there is a finitely supported real x with ‖x‖_∞ ≤ 1/K, 0 < N_{b,r}(x) ≤ 1/K and H_A(x) ≥ K·N_{b,r}(x). Then there is J ∈ 𝒥 with (r2) and dj ∈ ℓ^r, but Λ_A(J) = ∞. So r is not an exponent.
(b) Suppose that for every K ≥ 1 there is a finitely supported real x ≠ 0 with ‖x‖_∞ ≤ 1/K, H_A(x) ≤ 1/K and ‖x‖_r^r ≥ K·H_A(x). Then there is J ∈ 𝒥 with Λ_A(J) < ∞, but dj ∉ ℓ^r. So r is not an exponent.

*Proof.* Let x^{[i]}, i ≥ 1, be finitely supported, ‖x^{[i]}‖_∞ ≤ 2^{−i}, and let m_i ≥ 1 be integers. Let dj be 0 for small j and consist of m_1 translates of x^{[1]}, then m_2 translates of x^{[2]}, and so on, all by even numbers, consecutive translates being separated by more than 10L+10+deg b zeros. Then p_n ≥ ½ and dj_j → 0, so J−J_0 is compact and J ∈ 𝒥. Clearly ‖b(S)dj‖_2²+‖dj‖_r^r = Σm_iN_{b,r}(x^{[i]}) and ‖dj‖_r^r = Σm_i‖x^{[i]}‖_r^r. Moreover

(10.1) Λ_A(J) < ∞ ⟺ Σ_i m_iH_A(x^{[i]}) < ∞.

Indeed, H_A is a sum of local terms and invariant under even translations. So for x^{(n)} as in (T2)(a), n_0 = 1, and 2n in a gap between translates, H_A(x^{(n)}) is the sum of the values H_A(x^{[i]}) ≥ 0 over the translates to the left of 2n. If 2n is inside a translate of x^{[i]}, there is in addition the value of H_A at a truncation of x^{[i]}, which is between 0 and H_A(x^{[i]})+C by (0.1). Now (10.1) follows from (T2)(a).

(a) Choose x^{[i]} for K = 4^i, put N_i = N_{b,r}(x^{[i]}) ∈ (0,4^{−i}] and m_i = ⌈2^{−i}/N_i⌉. Then 2^{−i} ≤ m_iN_i ≤ 2^{−i}+4^{−i}. So (r2) and dj ∈ ℓ^r hold, but m_iH_A(x^{[i]}) ≥ 4^im_iN_i ≥ 2^i, and Λ_A(J) = ∞.
(b) Choose x^{[i]} for K = 2^i and m_i = ⌈1/‖x^{[i]}‖_r^r⌉. Then m_i‖x^{[i]}‖_r^r ≥ 1, so dj ∉ ℓ^r; and m_iH_A(x^{[i]}) ≤ H_A(x^{[i]})/‖x^{[i]}‖_r^r+H_A(x^{[i]}) ≤ 2^{1−i}, so Λ_A(J) < ∞. ∎

The matrix J in Lemma 8 is explicit as soon as the finite sequences x are; in every application below they are given by a formula, with parameters that tend to 0 or ∞ in a stated order.

## 11. Step 1: the end points

**Step 1.** If A(2) = 0 and r is an exponent for A, then r = μ(2)+2. If A(−2) = 0 and r is an exponent, then r = μ(−2)+2. (The other zeros of A are arbitrary.) Consequently, *if A(2) = A(−2) = 0 and μ(2) ≠ μ(−2), then A has no exponent.*

*Proof.* Let A(2) = 0, μ = μ(2) ≥ 2. For 0 < s ≤ 1 let J_s be the matrix with **dj_j = ½(j+1)^{−s}, j ≥ 1**, that is, 2(p_n−1) = ½(2n+1)^{−s}, q_n = ½(2n+2)^{−s}. Then dj_j → 0, so J_s ∈ 𝒥. The first differences of p_n and q_n are O(n^{−s−1}), hence in ℓ². By [I, Proposition 7.2] Λ_A(J_s) < ∞ if and only if
Σ_n(|2(p_n−1)+q_n|^{μ(2)+2}+|2(p_n−1)−q_n|^{μ(−2)+2}) < ∞.
The second bracket is O(n^{−s−1}), and its exponent is ≥ 2, so this part converges. The first bracket is between n^{−s}/4 and n^{−s} for large n. So Λ_A(J_s) < ∞ ⟺ s(μ+2) > 1. Since b(1) = 0, b(S)dj = O(j^{−s−1}) and (r2) holds. Finally dj ∈ ℓ^r ⟺ sr > 1. If r is an exponent, then for all s ∈ (0,1]: s(μ+2) > 1 ⟺ sr > 1. For s = 1 this gives r > 1. If 1 < r < μ+2, take s = 1/r: Λ_A(J_s) < ∞ but dj ∉ ℓ^r. If r > μ+2, take s = 1/(μ+2): Λ_A(J_s) = ∞, but (r2) and dj ∈ ℓ^r. So r = μ+2.
For A(−2) = 0 use the reflection of Section 8, that is, **dj_j = ½(−1)^j(j+1)^{−s}**. ∎

(Example: A = (2−y)^4(2+y)^2. The first family gives r = 6, the second one r = 4.)

## 12. Lemma 9 (waves near an interior zero): statement

Let θ ∈ (0,π), f ∈ C_c^∞(ℝ;ℝ), ζ ∈ C_c^∞(ℝ;ℂ), and for 0 < t ≤ t_0

(12.1) x^t_j = t[f(tj)+ζ(tj)e^{−iθj}+conj ζ(tj)·e^{iθj}].

Put c_θ = ½cot(θ/2) > 0, F(X) = ∫_{−∞}^X f(2X')dX', q_*(X) = ζ(2X)e^{2ic_θF(X)}/sin θ.

**Lemma 9.** (a) For every Ξ > 0, |𝔞_{x^t}(e^{−i(θ+tξ)})| → |a(2ξ;q_*)| as t → 0, uniformly for |ξ| ≤ Ξ; a(·;q) is as in (T9).
(b) Let 2cos θ be a zero of A of multiplicity 2k ≥ 2. Then liminf_{t→0}t^{−(2k+1)}H_A(x^t) ≥ c(‖q_*^{(k)}‖_2²+‖q_*‖_{2k+2}^{2k+2}) with c = c(A,θ) > 0 independent of f and ζ.

So a slowly varying part f of dj acts on the wave at θ as a gauge potential: the effective amplitude is ζe^{2ic_θF}, not ζ.

## 13. Proof of Lemma 9

*Step 1: the exact system.* Let |ξ| ≤ Ξ, φ = θ+tξ, y = 2cos φ, and let u be the solution of J_{x^t}u = yu with u_n = e^{−iφn} for large n. To the left of the perturbation u_n = 𝔞e^{−iφn}+𝔟e^{iφn}, 𝔞 = 𝔞_{x^t}(e^{−iφ}). Define A_n, B_n by u_n = A_ne^{−iφn}+B_ne^{iφn}, u_{n+1} = A_ne^{−iφ(n+1)}+B_ne^{iφ(n+1)}. The equation is u_{n+1}−yu_n+u_{n−1} = −r_n with r_n = ½x_{2n}u_{n−1}+x_{2n+1}u_n+½x_{2n+2}u_{n+1}. The function A_{n−1}e^{−iφm}+B_{n−1}e^{iφm} of m has the values u_{n−1}, u_n at m = n−1, n and solves the free equation, so its value at n+1 is yu_n−u_{n−1}. Hence

(13.1) A_n−A_{n−1} = e^{iφn}r_n/(2i sin φ), B_n−B_{n−1} = −e^{−iφn}r_n/(2i sin φ).

As x^t = O(t), A_{n−1} = A_n+O(t)(|A_n|+|B_n|), and the same for B. So in r_n we may replace u_{n−1} by A_ne^{−iφ(n−1)}+B_ne^{iφ(n−1)} with an error O(t²)(|A_n|+|B_n|). For a packet x_j = tΨ(tj)e^{−iωj} with smooth Ψ and for u_n = e^{iψn}, formula (1.2) with ζ = e^{−iω}, η = e^{iψ} gives r_n = tΨ(2tn)e^{−iω}(1+cos(ψ−ω))e^{i(ψ−2ω)n}+O(t²). We use this for ω = 0, θ, −θ, Ψ = f, ζ, ζ̄, and ψ = ∓φ, and insert it in (13.1). With f, ζ taken at 2tn and up to O(t²):

A_n−A_{n−1} = (t/(2i sin φ)){A_n[(1+cos φ)f + (1+cos(φ+θ))e^{−iθ}ζe^{−2iθn} + (1+cos(φ−θ))e^{iθ}ζ̄e^{2iθn}]
 + B_n[(1+cos φ)fe^{2iφn} + (1+cos(φ−θ))e^{−iθ}ζe^{2i(φ−θ)n} + (1+cos(φ+θ))e^{iθ}ζ̄e^{2i(φ+θ)n}]},

B_n−B_{n−1} = −(t/(2i sin φ)){A_n[(1+cos φ)fe^{−2iφn} + (1+cos(φ+θ))e^{−iθ}ζe^{−2i(φ+θ)n} + (1+cos(φ−θ))e^{iθ}ζ̄e^{−2i(φ−θ)n}]
 + B_n[(1+cos φ)f + (1+cos(φ−θ))e^{−iθ}ζe^{−2iθn} + (1+cos(φ+θ))e^{iθ}ζ̄e^{2iθn}]}.

Since φ = θ+tξ, we may replace φ by θ in the coefficients (not in the exponentials), and e^{2i(φ−θ)n} = e^{2iξtn} is a smooth function of tn. The other exponentials are e^{iνn} times smooth functions of tn with ν = ±2θ or ν = ±4θ. Here e^{±2iθ} ≠ 1. If e^{4iθ} = 1, then θ = π/2, and the coefficient 1+cos 2θ of these terms is 0. So with Y_n = (A_n,B_n)^T

(13.2) Y_{n−1} = (I − t𝖪(tn) − tΣ_ν e^{iνn}𝖪_ν(tn) + O(t²))Y_n, e^{iν} ≠ 1,

where 𝖪, 𝖪_ν are smooth matrix functions with compact support, depending smoothly on ξ, the sum is finite, and with c_θ = (1+cos θ)/(2 sin θ)

𝖪(X) = [ [−ic_θf(2X), −i e^{−iθ}ζ(2X)e^{2iξX}/sin θ], [i e^{iθ}ζ̄(2X)e^{−2iξX}/sin θ, ic_θf(2X)] ].

*Step 2: averaging.* Let 𝖦_n = I+tΣ_ν(1−e^{−iν})^{−1}e^{iνn}𝖪_ν(tn). Then 𝖦_n−𝖦_{n−1} = tΣ_νe^{iνn}𝖪_ν(tn)+O(t²), and Ỹ_n = 𝖦_n^{−1}Y_n satisfies Ỹ_{n−1} = (I−t𝖪(tn)+O(t²))Ỹ_n. Outside the support of the perturbation 𝖦_n = I. There are O(1/t) factors different from I, so by Euler's method Ỹ_n converges, uniformly for |ξ| ≤ Ξ, to the solution of Y' = 𝖪(X)Y, X = tn, with Y = (1,0)^T for large X. For n to the left of the perturbation A_n = 𝔞. So 𝔞_{x^t}(e^{−iφ}) → 𝖠(−∞), uniformly for |ξ| ≤ Ξ, Y = (𝖠,𝖡)^T.

*Step 3: the gauge transformation.* Put 𝖠 = e^{−ic_θF}𝖺, 𝖡 = e^{ic_θF}𝖻 and q̃(X) = −ie^{−iθ}ζ(2X)e^{2ic_θF(X)}/sin θ. As F'(X) = f(2X), the system Y' = 𝖪Y becomes 𝖺' = q̃e^{2iξX}𝖻, 𝖻' = conj(q̃)e^{−2iξX}𝖺, with |𝖺| = 1, 𝖻 = 0 for large X. This is the system in (T9) with the potential −conj q̃ and the spectral parameter −2ξ (a = 𝖺, b = 𝖻). By the last remark in (T9) |𝖠(−∞)| = |a(−2ξ;−conj q̃)| = |a(2ξ;q̃)| = |a(2ξ;q_*)|. This proves (a).

*Step 4: the energy.* By (T1) H_A(x^t) ≥ ½∫W_A log|𝔞_{x^t}|²dm over the two arcs |φ∓θ| ≤ tΞ, which are disjoint for small t, and |𝔞(z̄)| = |𝔞(z)|. Let A(y) = A_0(y−2cos θ)^{2k}(1+O(|y−2cos θ|)), A_0 > 0. For φ = θ+tξ we have 2cos φ−2cos θ = −2 sin θ·tξ+O(t²), so W_A(φ) = t^{2k}(4 sin²θ·A_0(2 sin θ)^{2k}ξ^{2k}+O(t)), and dm = t dξ/2π. With (a)
liminf_{t→0}t^{−(2k+1)}H_A(x^t) ≥ c∫_{−Ξ}^{Ξ}ξ^{2k}log|a(2ξ;q_*)|²dξ, c = c(A,θ) > 0.
Let Ξ → ∞, substitute 2ξ and use (0.5). ∎

## 14. Step 2: an interior zero gives an upper bound for r

**Step 2.** If 2cos θ_1, 0 < θ_1 < π, is a zero of A of multiplicity 2k ≥ 2, and r is an exponent for A, then r ≤ 2k+2.

*Proof.* Let r > 2k+2. Fix 0 ≤ χ ∈ C_c^∞(ℝ), χ = 1 on [−1,1], supp χ ⊂ [−2,2]. For ρ ≥ 1 and 0 < t ≤ 1 let

(14.1) **x_j = 2t·χ(tj/ρ)·cos θ_1j**,

that is, (12.1) with f = 0, ζ = χ(·/ρ), θ = θ_1. *Upper bound for N_{b,r}.* The polynomial b is divisible by (z−e^{iθ_1})^k(z−e^{−iθ_1})^k. We have (S−e^{∓iθ_1})^k(h_je^{∓iθ_1j}) = e^{∓iθ_1(j+k)}((S−1)^kh)_j, and for h_j = tχ(tj/ρ) the k-th difference is at most Ct(t/ρ)^k and vanishes except for Cρ/t indices. So ‖b(S)x‖_2² ≤ Ct²(t/ρ)^{2k}ρ/t = Cρ^{1−2k}t^{2k+1}. Moreover 0 < ‖x‖_r^r ≤ C_r t^rρ/t. *Lower bound for H_A.* By Lemma 9(b) with q_*(X) = χ(2X/ρ)/sin θ_1, liminf_{t→0}t^{−(2k+1)}H_A(x) ≥ c‖q_*‖_{2k+2}^{2k+2} ≥ c'ρ with c' > 0 independent of ρ. As r−1 > 2k+1, for every ρ there is t_ρ > 0 such that for 0 < t < t_ρ
N_{b,r}(x) ≤ 2Cρ^{1−2k}t^{2k+1}, H_A(x) ≥ ½c'ρt^{2k+1} ≥ c''ρ^{2k}N_{b,r}(x).
Given K, choose ρ with c''ρ^{2k} ≥ K, and then t so small that ‖x‖_∞ ≤ 1/K and N_{b,r}(x) ≤ 1/K. By Lemma 8(a) there is J ∈ 𝒥 with (r2), dj ∈ ℓ^r and Λ_A(J) = ∞. So r is not an exponent. ∎

*The matrix J:* dj consists of m_i translates of the sequences (14.1) with parameters ρ_i → ∞, t_i → 0 (t_i small, depending on ρ_i), m_i = ⌈2^{−i}/N_{b,r}(x^{[i]})⌉.

## 15. Step 3: interior zeros of multiplicity at least 4

**Step 3.** If A has an exponent and x_0 = 2cos θ_0 ∈ (−2,2) is a zero of A of multiplicity ≥ 4, then A(2) = A(−2) = A(x_0²−2) = A(2−x_0²) = 0.

*Proof.* Otherwise [I, Theorem 2] applies. Let **dj_j = (j+1)^{−1/4}cos(θ_0j+τ), j ≥ 1**, τ = 0 if x_0 ≠ 0 and τ = π/4 if x_0 = 0. By part (a) there, (r2) holds, dj ∈ ℓ^r for all r > 4, and Λ_A(J) = ∞. So no r > 4 is an exponent. By part (b) there is J' with dj'_j = dj_j+O(j^{−1/2}), Λ_A(J') < ∞ and dj' ∉ ℓ^4. As ℓ^r ⊂ ℓ^4 for 0 < r ≤ 4, no r ≤ 4 is an exponent. ∎

## 16. Step 4a: an interior zero and an end point with the same multiplicity 2k ≥ 4

**Step 4a.** Let A have a zero of multiplicity 2k ≥ 4 at 2cos θ_0, 0 < θ_0 < π, and a zero of the same multiplicity 2k at 2 (the other zeros are arbitrary). Then r = 2k+2 is not an exponent; so by Step 1 A has no exponent.

*Proof.* Fix a real g ∈ C_c^∞(ℝ), g ≢ 0, and χ_0 ∈ C_c^∞(ℝ), 0 ≤ χ_0 ≤ 1, χ_0 = 1 in a neighbourhood of supp g. For ν ≥ 1 and 0 < t ≤ 1 let

(16.1) **x_j = t[χ_0(tj)cos(νtj) + 2g(tj)cos θ_0j]**,

that is, (12.1) with θ = θ_0, ζ = g, f = f_ν, f_ν(X) = χ_0(X)cos νX.

*Upper bound for N_{b,2k+2}.* The polynomial b is divisible by (z−1)^{2k} and by (z−e^{±iθ_0})^k. As in Step 2, the 2k-th differences of tf_ν(tj) are at most C_νt^{1+2k}, at O(1/t) places, so
‖b(S)x‖_2² ≤ C_ν t^{4k+1}+C_g t^{2k+1}, ‖x‖_{2k+2}^{2k+2} ≤ C_g t^{2k+1},
where C_g does not depend on ν, because |f_ν| ≤ χ_0.

*Lower bound for H_A.* By Lemma 9(b) liminf_{t→0}t^{−(2k+1)}H_A(x) ≥ c‖q_ν^{(k)}‖_2², q_ν(X) = g(2X)e^{iF_ν(X)}/sin θ_0, F_ν(X) = 2c_{θ_0}∫_{−∞}^Xf_ν(2X')dX', c_{θ_0} = ½cot(θ_0/2) ≠ 0. We claim that ‖q_ν^{(k)}‖_2 → ∞ as ν → ∞. On supp g(2·) we have F_ν'(X) = 2c_{θ_0}cos 2νX. So there |F_ν^{(i)}| ≤ Cν^{i−1} for i ≥ 1, and |F_ν^{(k)}(X)| = 2c_{θ_0}(2ν)^{k−1}|τ(2νX)| with τ = cos or τ = sin. For l ≥ 1 the derivative (e^{iF_ν})^{(l)} is e^{iF_ν} times iF_ν^{(l)} plus a combination of products F_ν^{(i_1)}⋯F_ν^{(i_m)} with m ≥ 2, i_1+⋯+i_m = l; these products are O(ν^{l−m}) = O(ν^{l−2}). So (e^{iF_ν})^{(l)} = O(ν^{l−1}) for 1 ≤ l ≤ k, and by Leibniz' formula, as k ≥ 2,
|q_ν^{(k)}(X)| ≥ c ν^{k−1}|g(2X)τ(2νX)| − C ν^{k−2}, with q_ν^{(k)} = 0 outside supp g(2·).
Since ‖g(2·)τ(2ν·)‖_2² → ½‖g(2·)‖_2² > 0, ‖q_ν^{(k)}‖_2 ≥ cν^{k−1} for large ν.

*Conclusion.* Given K, choose ν with c‖q_ν^{(k)}‖_2² ≥ 8K·C_g, and then t so small that C_νt^{4k+1} ≤ C_gt^{2k+1}, H_A(x) ≥ ½c‖q_ν^{(k)}‖_2²t^{2k+1}, ‖x‖_∞ ≤ 1/K and 3C_gt^{2k+1} ≤ 1/K. Then 0 < N_{b,2k+2}(x) ≤ 3C_gt^{2k+1} ≤ 1/K and H_A(x) ≥ 4KC_gt^{2k+1} ≥ K·N_{b,2k+2}(x). By Lemma 8(a) there is J ∈ 𝒥 with (r2), dj ∈ ℓ^{2k+2} and Λ_A(J) = ∞: dj consists of translates of the sequences (16.1) with ν_i → ∞ and then t_i → 0. ∎

(For k = 1 the argument fails, in agreement with [I, Theorem 1(b)]: q_ν' stays bounded in L². If the zero is at −2 instead of 2, use the reflection.)

## 17. Step 4b: matrices with one open gap (rational angle)

**Step 4b.** Let 2cos θ_0, θ_0 ∈ πℚ∩(0,π), be a zero of A of multiplicity 2k ≥ 2, the other zeros being arbitrary. If r is an exponent for A, then r ≥ 2k+2.

*Proof.* Let 0 < r < 2k+2 and θ_0 = πl/N with 1 ≤ l ≤ N−1. By Lemma 1(b) there are λ_0 > 0 and, for 0 < λ ≤ λ_0, exactly one small **x(λ) ∈ 𝒫_N with E_+ = 2, E_− = −2, G_l = λ and G_h = 0 for h ≠ l**, and c|λ| ≤ |x(λ)| ≤ C|λ|. So the spectrum of J_{x(λ)} is [−2,2] without one gap (c_l−λ, c_l+λ), and |c_l−2cos θ_0| ≤ C|x(λ)| ≤ Cλ. On the gap A(y) ≤ C|y−2cos θ_0|^{2k} ≤ Cλ^{2k}. By Lemma 2(b) e_A(x(λ)) ≤ Cλ²·λ^{2k} = Cλ^{2k+2}. Let R = ⌈λ^{−2k}⌉ and

(17.1) x = x(λ)·1_{[0,2NR)}.

By Lemma 2(a) H_A(x) ≤ R·e_A(x(λ))+C|x(λ)|² ≤ Cλ². On the other hand x(λ) has in each period an entry of modulus |x(λ)| ≥ cλ, so ‖x‖_r^r ≥ R(cλ)^r ≥ c'λ^{r−2k}. Hence ‖x‖_r^r/H_A(x) ≥ c''λ^{r−2k−2} → ∞ as λ → 0 (if H_A(x) = 0 there is nothing to compare), while H_A(x) → 0 and ‖x‖_∞ → 0. By Lemma 8(b) there is J ∈ 𝒥 with Λ_A(J) < ∞ and dj ∉ ℓ^r. So r is not an exponent. ∎

*The matrix J:* dj consists of long pieces of the 2N-periodic sequences x(λ_i), λ_i → 0. For θ_0 = π/2 (N = 2, l = 1) one can take p_n = 1+(−1)^nλ/2, q_n = 0: the edges are ±(p_1+p_2) = ±2, and the gap is (−λ,λ).

## 18. Step 4c: the pure wave (irrational angle)

**Step 4c.** Let θ_0 ∈ (0,π)∖πℚ, let A have a zero of multiplicity ≥ 4 at x_0 = 2cos θ_0, and let A(2) = A(−2) = A(x_0²−2) = A(2−x_0²) = 0. Let J be the matrix with

(18.1) **dj_j = ½(j+1)^{−1/4}cos θ_0j, j ≥ 1**.

Then Λ_A(J) < ∞, but dj ∉ ℓ^4. So no r ≤ 4 is an exponent for A.

*Proof.* Σ|dj_j|^4 = (1/16)Σ cos⁴(θ_0j)/(j+1) = ∞, because cos⁴ has the mean value 3/8.

*Reduction.* For θ ∈ (0,π) let A_θ(y) = (y−2cos θ)^4(4−y²)²(y−2cos 2θ)²(y+2cos 2θ)². Since θ_0 ∉ πℚ, the points x_0, 2, −2, x_0²−2 = 2cos 2θ_0 and 2−x_0² are different. So A ≤ CA_{θ_0} in a neighbourhood of [−2,2], and by (T2)(b) it is enough to show Λ_{A_{θ_0}}(J) < ∞.

*Mean values.* Let H_s^θ be the forms in (0.2) for the weight A_θ, H_s^θ(x) = Σ_nΣ_l(c_l+(−1)^nc'_l)Πx_{n+l_i}; c_l and c'_l are linear in the coefficients of A_θ, so they are continuous in θ. Let M_s(θ) be the mean value over n of the n-th term for x_j = cos θj. Expanding the product of the cosines,

(18.2) M_s(θ) = 2^{−s}(Σ_{Σϵ_iθ≡0}σ_s^0(ϵ_1θ,…,ϵ_sθ)+Σ_{Σϵ_iθ≡π}σ_s^π(ϵ_1θ,…,ϵ_sθ)), ϵ ∈ {1,−1}^s, congruences mod 2π.

*Claim:* M_2(θ_0) = M_3(θ_0) = M_4(θ_0) = 0.

*Rational angles.* Let θ = πl/N, 1 ≤ l ≤ N−1, and η_j = cos θj, so η ∈ 𝒫_N. By Lemma 2(a), e_{A_θ}(λη) has the Taylor series Σ_{s≥2}2N·M_s(θ)λ^s. We show that e_{A_θ}(λη) = O(λ^6); then M_s(θ) = 0 for 2 ≤ s ≤ 5. The only non-zero coefficients of λη are ĉ_{±l} = λ/2. We use Lemma 2(b) for A_θ.
– h = l: |G_l| ≤ Cλ, |c_l−2cos θ| ≤ Cλ, and A_θ has a zero of order ≥ 4 at 2cos θ. The contribution is O(λ²·λ^4).
– 1 ≤ h ≤ N−1, h ≠ l: by Lemma 1(b) the linear part 2e^{iθ_h}ĉ_h of G_h is 0. By Lemma 1(c) a quadratic monomial in ĉ_{±l} can occur only if 2θ_h ≡ 0 or ±4θ (mod 2π); as 0 < θ_h < π, this means θ_h ≡ ±2θ (mod π), that is, x_h = ±2cos 2θ. In this case |G_h| ≤ Cλ², |c_h−x_h| ≤ Cλ, and A_θ has a zero of order ≥ 2 at x_h; the contribution is O(λ^4·λ²). In all other cases G_h = O(λ³), and the contribution is O(λ^6).
– The edges: ĉ_0 = ĉ_N = 0, so E_±∓2 = O(λ²) by Lemma 1(b). As A_θ has zeros of order ≥ 2 at ±2, the contribution is O(λ^{2(2+3/2)}) = O(λ^7).

*Irrational angles.* Let s ∈ {2,4} and M*_s(θ) = 2^{−s}Σ_{Σϵ_i=0}σ_s^0(ϵ_1θ,…,ϵ_sθ), a continuous function of θ ∈ (0,π). If 4θ ∉ πℤ, then Σϵ_iθ ∈ {0,±2θ,±4θ} is in πℤ only if Σϵ_i = 0, and so M_s(θ) = M*_s(θ). Hence M*_s = 0 at all θ ∈ πℚ∩(0,π) with 4θ ∉ πℤ, a dense set, and M*_s = 0 on (0,π). So M_s(θ_0) = M*_s(θ_0) = 0 for s = 2, 4. For s = 3 Σϵ_iθ_0 ∈ {±θ_0,±3θ_0} is not in πℤ, and M_3(θ_0) = 0. This proves the claim.

*Conclusion.* Let A = A_{θ_0}, ϱ_j = ½(j+1)^{−1/4}, η_j = cos θ_0j, x^{(n)} = dj·1_{[2,2n)}. By (0.2) with M = 4, H_A(x^{(n)}) = Σ_{s=2}^4H_s(x^{(n)})+O(Σϱ_j^5), and Σϱ_j^5 < ∞. Let f^{(s)}_i = Σ_l(c_l+(−1)^ic'_l)Π_mη_{i+l_m}. Since Π_mϱ_{i+l_m} = ϱ_i^s(1+O(1/i)) and Σϱ_i^s/i < ∞, and since boundedly many terms near the ends are bounded,
H_s(x^{(n)}) = Σ_{2≤i<2n}ϱ_i^sf^{(s)}_i+O(1), uniformly in n.
f^{(s)} is a finite sum of waves with the mean value M_s(θ_0) = 0, so its partial sums are bounded. As ϱ_i^s is decreasing, Abel summation shows that H_s(x^{(n)}) = O(1). So sup_nH_A(x^{(n)}) < ∞, and Λ_A(J) < ∞ by (T2)(a). Since ℓ^r ⊂ ℓ^4 for r ≤ 4, no r ≤ 4 is an exponent. ∎

## 19. Step 5: a zero of multiplicity 2k ≥ 6 at one end point, A ≠ 0 at the other one

**Lemma 10.** Let μ(2) = 2k ≥ 6 and A(−2) > 0 (the other zeros are arbitrary). For u ∈ C_c^∞(ℝ;ℝ) and x^t_j = t²u(tj)
H_A(x^t) = t^{11}((A(−2)/2048)∫(u')^4dX + O(t)) as t → 0.

*Proof.* *(1)* Let x^t_j = t²u^t(tj)+t^6(−1)^jw^t(tj) as in Step 1 of the proof of Lemma 5. We claim H_A(x^t) = t^{11}(E(u^0,w^0)+O(t)) with

(19.1) E(u,w) = ½A(−2)∫w²dX+∫wP(u)dX+E_1(u), P(u) = κ_1u'²+κ_2uu''+κ_3u³,

real numbers κ_i, and an integral E_1(u) of a polynomial in u,u',… whose monomials have degree ≥ 3. We expand as in Lemma 5; n_1 is the number of factors w^t.
– n_1 = 0: for s = 2 the symbol ½A(2cos φ) vanishes to the order 4k ≥ 12, and the term is O(t^{3+4k}) = O(t^{15}). For s = 3, 4, 5 the order is at least 12−2s by Lemma 5, and the term is t^{11}(ℬ_{(0,…,0),12−2s}(u^0,…,u^0)+O(t)); for s = 6 it is t^{11}(ℬ_{(0,…,0),0}+O(t)). These four numbers add up to E_1(u^0).
– n_1 = 1: nothing for s = 2. For s = 3 the order at (0,0,π) is at least 2 (Lemma 3), and the term is t^{11}(3ℬ_{(0,0,π),2}(u^0,u^0,w^0)+O(t)). On Π the quadratic part of the symbol can be written with ξ_1, ξ_2 only, so this is ∫w(κ_1u'²+κ_2uu''). For s = 4 the term is t^{11}(4ℬ_{(0,0,0,π),0}(u^0,u^0,u^0,w^0)+O(t)), which gives κ_3∫wu³. For s ≥ 5 it is O(t^{13}).
– n_1 = 2, s = 2: t^{12−1}(½A(−2)∫w²+O(t)). The terms with n_1 = 2, s ≥ 3 or n_1 ≥ 3, and the remainder in (0.2), are O(t^{13}).

*(2)* Since H_A ≥ 0, E(u,w) ≥ 0 for all real u, w ∈ C_c^∞. By Lemma 4(a),(b) for u = ℳ(g): t^{11}(E(u,w_*)+O(t)) = O(t^{4k+3}) = O(t^{15}) with w_* = −u'²/32. So E(ℳ(g),w_*) = 0, and for this u the quadratic functional w ↦ E(u,w) ≥ 0 has a minimum at w_*. Hence its derivative vanishes there: A(−2)w_*+P(u) = 0, that is,

(19.2) P(u) = (A(−2)/32)u'²

for all u = ℳ(g), and by the first part of Lemma 4(c) for all u. Now for u = ℳ(g)
E_1(u) = E(u,w_*)−½A(−2)∫w_*²−∫w_*P(u) = −(A(−2)/2048)∫u'^4+(A(−2)/1024)∫u'^4 = (A(−2)/2048)∫u'^4.
By the second part of Lemma 4(c) E_1(u) = (A(−2)/2048)∫u'^4 for all u. Take w = 0. ∎

(By (19.1) and (19.2), E(u,w) = ½A(−2)∫(w+u'²/32)²dX: near the end point −2 the sequence x^t acts as the potential t^6(w+u'²/32), up to a factor.)

**Step 5.** Let A have a zero of multiplicity 2k ≥ 6 at 2, and A(−2) ≠ 0. Then r = 2k+2 is not an exponent; so by Step 1 A has no exponent. The same holds with 2 and −2 exchanged.

*Proof.* Fix a real u ∈ C_c^∞(ℝ), u ≢ 0, and let **x_j = t²u(tj)**. By Lemma 10 H_A(x) ≥ ct^{11} for small t, since ∫u'^4 > 0. The polynomial b is divisible by (z−1)^{2k}, so ‖b(S)x‖_2² ≤ C(t^{2+2k})²t^{−1} = Ct^{4k+3}, and ‖x‖_{2k+2}^{2k+2} ≤ Ct^{2(2k+2)−1} = Ct^{4k+3}. So 0 < N_{b,2k+2}(x) ≤ Ct^{4k+3} and H_A(x)/N_{b,2k+2}(x) ≥ c't^{8−4k} → ∞ as t → 0, because k ≥ 3. Lemma 8(a) gives J ∈ 𝒥 with (r2), dj ∈ ℓ^{2k+2}, Λ_A(J) = ∞; dj consists of translates of t_i²u(t_ij), t_i → 0. For −2 use the reflection. ∎

This is an independent proof of [III, Proposition 11.2]. For 2k = 4 the two quantities are of the same order t^{11}, in agreement with Claim F.

## 20. The "only if" part of Claim E

**Theorem.** If A ≥ 0, A ≢ 0, has an exponent, then A is one of the weights (i)–(iv) of Section 9.

*Proof.* Let r be an exponent for A. If all zeros of A in [−2,2] are double, or if there are none, A is of type (ii) or (i). So let some zero in [−2,2] have multiplicity ≥ 4.

*(A) Suppose that A has a zero x_0 = 2cos θ_0 ∈ (−2,2) of multiplicity 2k ≥ 4.* By Step 3, A(2) = A(−2) = A(x_0²−2) = A(2−x_0²) = 0. By Step 1, μ(2) = μ(−2) = r−2 =: 2k_1, k_1 ≥ 1. By Step 2,

(20.1) every zero of A in (−2,2) has multiplicity ≥ r−2 = 2k_1; in particular k ≥ k_1.

If k = k_1, then k_1 ≥ 2 and Step 4a gives a contradiction. So k > k_1, that is, r = 2k_1+2 < 2k+2. If θ_0 ∈ πℚ, Step 4b gives a contradiction. So θ_0 ∉ πℚ. If k_1 = 1, then r = 4, and Step 4c gives a contradiction. So k_1 ≥ 2. Then by (20.1) all zeros of A in (−2,2) have multiplicity ≥ 4, and Step 3 applies to each of them: if 2cos θ, 0 < θ < π, is a zero of A, then so is (2cos θ)²−2 = 2cos 2θ. By induction A(2cos 2^mθ_0) = 0 for all m ≥ 0, because 2^mθ_0 ∉ πℤ. As A has finitely many zeros, 2cos 2^mθ_0 = 2cos 2^{m'}θ_0 for some m < m', so (2^{m'}∓2^m)θ_0 ∈ 2πℤ and θ_0 ∈ πℚ, a contradiction. Hence the case (A) is impossible.

*(B) So all zeros of A in (−2,2) are double, and an end point e ∈ {2,−2} is a zero of multiplicity μ(e) ≥ 4.* By Step 1 r = μ(e)+2 ≥ 6. If A had a zero in (−2,2), Step 2 with k = 1 would give r ≤ 4. So A has no zeros in (−2,2). If both 2 and −2 are zeros, then μ(2) = μ(−2) by Step 1, and A is of type (iii). If only one of them is a zero, its multiplicity is not ≥ 6 by Step 5; so it is 4, and A is of type (iv). ∎

**Claim E is proved (level 1):** the "if" part and the value of r are Section 9, the "only if" part is this theorem.

**The matrices J, case by case.** Every A that is not of the types (i)–(iv) belongs to one of the following cases. ("Blocks" = concatenation of translates as in Lemma 8; the test for r is always against the value of r that is forced by another zero of A.)

| Case | J (dj_j for j ≥ 1) | what happens | proof |
|---|---|---|---|
| ±2 are zeros, μ(2) ≠ μ(−2) (other zeros arbitrary) | ½(j+1)^{−s} and ½(−1)^j(j+1)^{−s} | (r2) holds; Λ_A < ∞ iff s(μ(±2)+2) > 1: two different r | Step 1 |
| interior zero x_0 of multiplicity ≥ 4, A ≠ 0 at one of 2, −2, x_0²−2, 2−x_0² (so also: several zeros or one zero, all in (−2,2), or only one end point is a zero) | (j+1)^{−1/4}cos(θ_0j+τ), and J' = this + O(j^{−1/2}) (explicit formula: J^{(1)} in Section 21) | (r2), dj ∈ ℓ^r ∀r>4, Λ_A = ∞; resp. Λ_A(J') < ∞, dj' ∉ ℓ^4 | Step 3 |
| an end point e and an interior zero x_1 with μ(x_1) < μ(e) (for example: x_1 double, μ(e) ≥ 4) | blocks 2tχ(tj/ρ)cos θ_1j, ρ → ∞, t → 0 | r = μ(e)+2 is forced; (r2), dj ∈ ℓ^r, but Λ_A = ∞ | Steps 1, 2 |
| ±2 and an interior zero, all of multiplicity 2k ≥ 4 | blocks t[χ_0(tj)cos(νtj)+2g(tj)cos θ_0j], ν → ∞, t → 0 | r = 2k+2 is forced; (r2), dj ∈ ℓ^r, but Λ_A = ∞ | Steps 1, 4a |
| ±2 of multiplicity 2k_1, interior x_0 of multiplicity 2k > 2k_1, k ≥ 2, θ_0 ∈ πℚ | long pieces of the 2N-periodic x(λ) with one gap (c_l−λ,c_l+λ), λ → 0 | r = 2k_1+2 is forced; Λ_A < ∞, but dj ∉ ℓ^r | Steps 1, 4b |
| the same, θ_0 ∉ πℚ, A(±(x_0²−2)) = 0, k_1 = 1 | ½(j+1)^{−1/4}cos θ_0j | r = 4 is forced; Λ_A < ∞, but dj ∉ ℓ^4 | Steps 1, 4c |
| one end point, multiplicity 2k ≥ 6, no interior zero | blocks t²u(tj), t → 0 | r = 2k+2 is forced; (r2), dj ∈ ℓ^r, but Λ_A = ∞ | Steps 1, 5 |

---

## 21. Supplement: Step 3 without [I, Theorem 2], and a second proof of Step 4c

This section is not needed for the proof above; it replaces the citation in Step 3 by a direct proof with Lemmas 1 and 2. For θ ∈ (0,π), τ ∈ ℝ let
η_j = cos(θj+τ), **V_j = −⅛(cot²(θ/2)+(−1)^jtan²(θ/2))·sin²(θj+τ)**.
V is a sum of waves with frequencies in 𝔽_θ = {0, π, ±2θ, ±2θ+π}; let V̂(ω) be the coefficient of e^{iωj}. The energies 2cos ω, ω ∈ 𝔽_θ, are ±2 and ±2cos 2θ = ±((2cos θ)²−2).

**Lemma 11.** Let θ = πl/N, 1 ≤ l ≤ N−1, and let A vanish at 2cos θ to the order ≥ 4. For U ∈ 𝒫_N and λ → 0
e_A(λη+λ²U) = λ^4·N·Σ_ωA(2cos ω)|Û(ω)−V̂(ω)|² + O(λ^5), ω ∈ {πh/N: h ∈ ℤ/2N}.

*Proof.* *(1) For x = λη+λ²V we have E_± = ±2+O(λ³), G_l = 2λe^{iθ}η̂(θ)+O(λ³), G_h = O(λ³) for h ≠ l.* Write η_j = Σ_ζ ξ_ζζ^j, ζ ∈ {e^{±iθ}}, ξ_{e^{±iθ}} = ½e^{±iτ}, and D = J_η−J_0. By (1.2) D maps (ω_0^n)_n to Σ_ζ ξ_ζζ(1+Re(ζω_0))((ζ²ω_0)^n)_n. By second order perturbation theory the parts of E_+, E_−, G_h that are quadratic in x = η are ⟨D(y_0−J_0)^{−1}(1−P_0)De_{ω_0},e_{ω_1}⟩, e_ω = (ω^n)_n, y_0 = 2Re ω_0, with ω_0 = ω_1 = 1 for E_+, ω_0 = ω_1 = −1 for E_−, and ω_0 = e^{−iθ_h}, ω_1 = e^{iθ_h} for G_h. (For G_h: 𝖬 = V*J_xV differs from Bloch's form P_0J_xP(x)(P_0P(x)P_0)^{−1} of the effective operator only by a similarity with a factor I+O(|x|²), so only in the third order, since 𝖬 = x_h+O(|x|).) In all three cases ω_1 = ω̄_0. This number is the sum over the pairs (ζ_1,ζ_2) with ζ_1²ζ_2²ω_0 = ω̄_0, that is, ζ_1ζ_2 = σω̄_0, σ = ±1, of
ξ_{ζ_1}ξ_{ζ_2}ζ_1ζ_2(1+Re(ζ_1ω_0))(1+Re(ζ_2ζ_1²ω_0))/(2Re ω_0−2Re(ζ_1²ω_0)).
Here ζ_1ω_0 = σζ̄_2, ζ_2ζ_1²ω_0 = σζ_1, ζ_1²ω_0 = σζ_1ζ̄_2, Re ω_0 = σRe(ζ_1ζ_2), and Re(ζ_1ζ_2)−Re(ζ_1ζ̄_2) = −2 Im ζ_1 Im ζ_2 ≠ 0. So the summand is −¼ω̄_0ξ_{ζ_1}ξ_{ζ_2}c^σ(ζ_1)c^σ(ζ_2), where for ζ = e^{iα}: c^+(ζ) = (1+cos α)/sin α = cot(α/2), c^−(ζ) = (1−cos α)/sin α = tan(α/2). (The intermediate vector is not in Ran P_0, since ζ_i² ≠ 1.) On the other hand Σ_ζξ_ζc^+(ζ)ζ^j = i cot(θ/2) sin(θj+τ), and the same with c^−, tan. So
V_j = ⅛[(Σ_ζξ_ζc^+(ζ)ζ^j)²+(−1)^j(Σ_ζξ_ζc^−(ζ)ζ^j)²], V̂(ω) = ⅛Σ_{σ=±1}Σ_{ζ_1ζ_2=σe^{iω}}ξ_{ζ_1}ξ_{ζ_2}c^σ(ζ_1)c^σ(ζ_2).
Hence the quadratic parts of E_+, E_−, G_h at η are −2V̂(0), 2V̂(π), −2e^{iθ_h}V̂(θ_h). With the linear parts in Lemma 1(b) this gives (1).

*(2)* By (1), Lemma 2(b), and since A vanishes to the order ≥ 4 at 2cos θ and |c_l−2cos θ| = O(λ), e_A(λη+λ²V) ≤ C(λ²λ^4+λ^6+λ^{3·3/2}) = O(λ^{9/2}). Let e^{[s]} be the homogeneous parts of e_A (and the symmetric multilinear forms). e^{[2]}(U) = N·Σ_ωA(2cos ω)|Û(ω)|², so e^{[2]}(η,·) = 0. As e_A(λη) = λ³e^{[3]}(η)+O(λ^4) ≥ 0 for both signs of λ, e^{[3]}(η) = 0. So e_A(λη+λ²U) = λ^4𝔮(U)+O(λ^5) with 𝔮(U) = e^{[2]}(U)+3e^{[3]}(η,η,U)+e^{[4]}(η). Since e_A ≥ 0, 𝔮 ≥ 0 on 𝒫_N, and 𝔮(V) = 0 by the first estimate. So the quadratic function 𝔮 has a minimum at V, and 𝔮(U) = 𝔮(V)+e^{[2]}(U−V) = e^{[2]}(U−V). ∎

**Proposition 12.** Let 2cos θ_0, 0 < θ_0 < π, be a zero of A of order ≥ 4, let τ ∈ ℝ, η, V as above with θ = θ_0, ρ_j = ½(j+1)^{−1/4} and σ ∈ {0,1}. Let J^{(σ)} be a matrix with **dj_j = ρ_jη_j+σρ_j²V_j for j ≥ j_0**, dj_j = 0 for j < j_0, where j_0 is so large that |dj_j| ≤ 1. Then, with 𝖰 = ½Σ_ωA(2cos ω)|V̂(ω)|² and x^{(n)} = dj·1_{[2n_0,2n)}, 2n_0 ≥ j_0,
H_A(x^{(n)}) = (1−σ)𝖰·Σ_{j<2n}ρ_j^4+O(1) as n → ∞.

*Proof.* Insert x = ρη+σρ²V in (0.2), M = 4, and collect the terms of order ρ^2, ρ^3, ρ^4. Shifts of ρ give factors 1+O(1/j), and Σ_jρ_j²/j < ∞; terms of order ρ^s, s ≥ 5, are summable. So, as in Step 4c, H_A(x^{(n)}) = Σ_{s=2}^4Σ_{j<2n}ρ_j^sf_j^{(s)}+O(1), where the f^{(s)} are finite sums of waves, and by Abel summation each inner sum is the mean value of f^{(s)} times Σρ_j^s, up to O(1). Let 𝔇_s be the mean value of f^{(s)}: 𝔇_2 = ⟨H_2(η)⟩ = 0, because A(2cos θ_0) = 0, 𝔇_3 = ⟨H_3(η)⟩+2⟨H_2(η,σV)⟩, 𝔇_4 = ⟨H_2(σV)⟩+3⟨H_3(η,η,σV)⟩+⟨H_4(η)⟩, where ⟨·⟩ is the mean value over j. We have to show 𝔇_3 = 0 and 𝔇_4 = (1−σ)𝖰.
*θ_0 ∈ πℚ:* λ³·2N𝔇_3+λ^4·2N𝔇_4 is the part of degree ≤ 4 of e_A(λη+λ²σV), and Lemma 11 with U = σV gives 𝔇_3 = 0, 𝔇_4 = ½(σ−1)²Σ_ωA(2cos ω)|V̂(ω)|².
*θ_0 ∉ πℚ:* Frequencies whose sum is in πℤ have the form Σ(n_iθ_0+m_iπ) with Σn_i = 0. In 𝔇_3 the number Σn_i is odd (±1 or ±3), so 𝔇_3 = 0. For 𝔇_4 let 2m be the order of the zero 2cos θ_0 of A, and for θ near θ_0 let A_θ(y) = A(y)(y−2cos θ)^{2m}/(y−2cos θ_0)^{2m}, a nonnegative polynomial whose coefficients are continuous in θ, and let η^θ, V^θ be formed with θ and the same τ. 𝔇_4(θ), formed with A_θ, η^θ, V^θ, is a finite sum of values of symbols times products of amplitudes, over the resonant tuples of frequencies. If nθ ∉ πℤ for 1 ≤ n ≤ 4, these are the tuples with Σn_i = 0, and the six elements of 𝔽_θ are different. So 𝔇_4(θ) and ½Σ_ωA_θ(2cos ω)|V̂^θ(ω)|² are continuous at θ_0. By the first case 𝔇_4(θ) = (1−σ)·½Σ_ωA_θ(2cos ω)|V̂^θ(ω)|² for θ ∈ πℚ near θ_0, and θ → θ_0 gives the claim. ∎

**Second proof of Step 3.** Let 2cos θ_0 = x_0 be a zero of order ≥ 4; take τ = 0 if x_0 ≠ 0, τ = π/4 if x_0 = 0. J^{(1)}: H_A(x^{(n)}) = O(1), so Λ_A(J^{(1)}) < ∞, while Σ|dj_j|^4 = ∞, as Σρ_j^4 = ∞ and dj_j = ρ_jη_j+O(ρ_j²). *So no r ≤ 4 is an exponent for a weight with an interior zero of multiplicity ≥ 4.* J^{(0)}: (b(S)dj)_j = O(j^{−5/4}), so (r2) holds, and dj ∈ ℓ^r for all r > 4; if 𝖰 > 0, then Λ_A(J^{(0)}) = ∞, and no r > 4 is an exponent. It remains to see that 𝖰 > 0 if A ≠ 0 at one of the points ±2, ±(x_0²−2), that is, that V̂(ω) ≠ 0 for all ω ∈ 𝔽_{θ_0}. Let C = cot²(θ_0/2), T = tan²(θ_0/2). V_j = −(1/16)(C+(−1)^jT)(1−cos(2θ_0j+2τ)).
– θ_0 ≠ π/2: then C ≠ T, V̂(0) = −C/16, V̂(π) = −T/16; V̂(2θ_0) = e^{2iτ}C/32 and V̂(2θ_0+π) = e^{2iτ}T/32 if 4θ_0 ≢ π (mod 2π); if 4θ_0 ≡ π, then 2θ_0 ≡ −2θ_0+π and V̂(2θ_0) = (e^{2iτ}C+e^{−2iτ}T)/32 ≠ 0, and in the same way V̂(2θ_0+π) ≠ 0. V̂(−ω) = conj V̂(ω).
– θ_0 = π/2, τ = π/4: C = T = 1, V_j = −(1+(−1)^j)/16, V̂(0) = V̂(π) = −1/16, and ±(x_0²−2) = ∓2. ∎

**Second proof of Step 4c.** If A(±2) = A(±(x_0²−2)) = 0, then 𝖰 = 0, and by Proposition 12 with σ = 0 the pure wave J^{(0)} has Λ_A(J^{(0)}) < ∞, dj ∉ ℓ^4. (This holds for all θ_0 ∈ (0,π), rational or not.) ∎

So with this section Claim E depends only on Claim F, on [I, Theorem 1(b)] and [III, Theorem 1.2] ("if" part), on [I, Proposition 7.2] (Step 1; see Section 22), and on the tools (T1)–(T9).

## 22. Supplement: Step 1 without [I, Proposition 7.2]

Let A(2) = 0, μ = μ(2) ≥ 2, and let A(−2) be arbitrary. We show again, with blocks of constants, that an exponent r must be μ+2. Let N = 1 and x_j = λ for all j, −δ_1 < λ < 0. By Lemma 3(ii) (the formulas for E_± hold for every A) E_+ = 2+2λ, E_− = −2. Put e(λ) = e_A(x).

*Claim: c|λ|^{μ+2} ≤ e(λ) ≤ C|λ|^{μ+2}.* The upper bound is contained in the proof of Lemma 2(b): the spectrum of J_x is in [−2,2], so the eigenvalues contribute a bounded amount to H_A(x·1_{[0,2R)}), and the integral over (E_+,2] is at most C(2−E_+)^{μ+2}. For the lower bound let y = 2cos φ ∈ (E_+,2). With p = 1+λ/2, q = λ the one-step matrix M has the spectral radius ϱ(y), log ϱ(y) = arcosh((y−q)/(2p)) ≥ c(y−E_+)^{1/2}, because (y−q)/(2p)−1 = (y−E_+)/(2p). For real y the matrix [[𝔞, conj 𝔟],[𝔟, conj 𝔞]] of x_R = x·1_{[0,2R)} describes the passage from the right to the left in the basis e^{±iφn}; it is of the form 𝖡_1(φ)M^{−R}𝖡_2(φ) with invertible 𝖡_i(φ). So 2|𝔞_{x_R}| ≥ c(φ)ϱ(y)^R and liminf_R R^{−1}log|𝔞_{x_R}| ≥ log ϱ(y). By (T1), Lemma 2(a) and Fatou's lemma
e(λ) ≥ (1/π)∫_{E_+}^2A(y)√(4−y²)·log ϱ(y)dy ≥ c∫_{E_+}^2(2−y)^{μ+1/2}(y−E_+)^{1/2}dy = c'|λ|^{μ+2}.

*Blocks.* Let **x = λ·1_{[0,2R)}**. By Lemma 2(a) |H_A(x)−R·e(λ)| ≤ Cλ². As b(1) = 0, only boundedly many entries of b(S)x are not 0, so ‖b(S)x‖_2² ≤ Cλ²; and ‖x‖_r^r = 2R|λ|^r.
– If r < μ+2, let R = ⌈|λ|^{−μ}⌉. Then H_A(x) ≤ Cλ² and ‖x‖_r^r ≥ 2|λ|^{r−μ}, so ‖x‖_r^r/H_A(x) ≥ c|λ|^{r−μ−2} → ∞ as λ → 0. By Lemma 8(b) r is not an exponent.
– If r > μ+2, let R = ⌈K_1|λ|^{−μ}⌉, K_1 ≥ 1. Then H_A(x) ≥ (cK_1−C)λ², and N_{b,r}(x) ≤ Cλ²+4K_1|λ|^{r−μ} ≤ 2Cλ² if |λ| is small (depending on K_1). So H_A(x)/N_{b,r}(x) ≥ (cK_1−C)/(2C), which is as large as we like. By Lemma 8(a) r is not an exponent. ∎

With Sections 21 and 22 the "only if" part of Claim E uses from [I], [II], [III] only the tools (T1)–(T9).

## 23. Supplement: a closed formula for J in Step 2

Let 2cos θ_1 be a zero of A of multiplicity 2k ≥ 2, 0 < θ_1 < π, s = 1/(2k+2), and let J have the entries **dj_j = ½(j+1)^{−s}cos θ_1j, j ≥ 1**. Then (r2) holds and dj ∈ ℓ^r for every r > 2k+2, but Λ_A(J) = ∞.

*Proof.* The first two statements are clear (Section 9). Let λ_j = ½(j+1)^{−s} and y^{[i]} = dj·1_{[2^i,2^{i+1})}. The error in (0.1) comes from the terms t̃_k with k near n, so it is at most C·max|x_j|² over |j−2n| ≤ C. Hence for i_0 < I
H_A(dj·1_{[2^{i_0},2^I)}) ≥ Σ_{i_0≤i<I}H_A(y^{[i]})−CΣ_iλ_{2^i}², Σ_iλ_{2^i}² < ∞,
and by (T2)(a) it is enough to show H_A(y^{[i]}) ≥ c > 0 for all large i. Let R = 2^i, λ = λ_{2R}, so λ ≤ λ_j ≤ 2λ on the block, and R^{−1} ≤ Cλ^{2k+2}. Let φ = θ_1+δ, |δ| ≤ κλ/16, κ = 1/(2 sin θ_1). As in Step 1 of Section 13, with λ_{2n}/2 in place of tζ and without f, and after the averaging of Step 2 there (the differences of the amplitudes are O(λ/R) = O(λ²)), the vector Z_n = diag(e^{−iδn},e^{iδn})Ỹ_n satisfies
Z_{n−1} = (I+iδ·diag(1,−1)−λ_{2n}𝖪_0+O(λ²))Z_n, 𝖪_0 = κ[[0,−ie^{−iθ_1}],[ie^{iθ_1},0]], Ỹ_n = (I+O(λ))Y_n.
(At boundedly many n near the two ends of the block, where the amplitude jumps to 0, the error is O(λ) instead of O(λ²); this does not matter below.)
𝖪_0 is Hermitian with the eigenvalues ±κ. Let P, Q be the projections to the eigenvectors for −κ and κ, p_n = |PZ_n|, q_n = |QZ_n|. For small λ
p_{n−1} ≥ (1+κλ_{2n})p_n−⅛κλ_{2n}(p_n+q_n), q_{n−1} ≤ (1−κλ_{2n})q_n+⅛κλ_{2n}(p_n+q_n).
So p_n ≥ ½q_n implies p_{n−1} ≥ (1+½κλ_{2n})p_n and p_{n−1} ≥ ½q_{n−1}. At the right end Y = (1,0)^T, and since the eigenvectors of 𝖪_0 have components of equal modulus, p_n ≥ ½q_n, p_n ≥ ½ there. Hence at the left end |Y| ≥ c·exp(cλR), |𝔞|² = ½(1+|Y|²) and log|𝔞| ≥ cλR−C ≥ c'λR for large i, as λR → ∞. By (T1)
H_A(y^{[i]}) ≥ ∫_{|δ|≤κλ/16}W_A log|𝔞|²dm ≥ cλR∫_{|δ|≤κλ/16}|δ|^{2k}dδ ≥ cRλ^{2k+2} ≥ c. ∎

## 24. What was used, numerical checks, remarks

**Used from the project papers** (all in the list of the statements file): [I, Theorem 1(b)] and [III, Theorem 1.2] ("if" part of Claim E, types (ii), (iii)); [III, Theorem 1.5(b)] with m = 2 (lower bound in Claim F); [III, Lemmas 2.3, 2.5, 2.6, 4.1–4.3, 4.6, Proposition 5.2] and [II, Lemma 5.2] (tools (T1)–(T9)). [I, Theorem 2] and [I, Proposition 7.2] are quoted in Steps 3 and 1, but Sections 21 and 22 replace them; [III, Proposition 11.2] and [III, Lemma 8.1] are not used (Step 5 and Lemma 5 have own proofs; Lemma 5 follows the idea of [III, Lemma 8.1]: test sequences from the Geronimus map). *From the literature:* [NPVY, Theorem 1.4, Corollary 2.3, Lemma 6.8] (inside (T2), (T3)), Denisov's theorem (inside (T2)(c)), the inequality of Gagliardo and Nirenberg. None of these results was proved again here.

**Order of the constants.** Prop. 7: δ_0 = 1/40 fixed, then C, c, then δ. Step 2: r, then ρ (large), then t (small, depending on ρ). Step 4a: g, χ_0, then ν (large), then t (small, depending on ν). Step 4b: λ (small), then R = ⌈λ^{−2k}⌉. Step 5: u, then t. Step 1, second proof: K_1 (large), then λ (small, depending on K_1), then R.

**Numerical checks** (40 to 60 digits, trace formula for H_A; double precision for item 4, Lemma 9(a); they are not part of the proofs). Scripts in the folder `n149_blind_reconstruction_2_code`: hA.py (H_A), t1.py (item 1), t7.py (2), t6.py (3), t3.py and t4.py (4), t5.py (5), t2.py and t8.py (6).
1. (4.1) symbolically. Lemma 10 for A = (2−y)^6, u = e^{−X²}: H_A/t^{11} = 1.377, 1.316, 1.3226 for t = 0.1, 0.05, 0.03; predicted limit 2∫u'^4 = 1.3293. With the correction w = −u'²/32 the value drops to order t^{15}.
2. Lemma 5 for A = (2−y)^4, u = ±e^{−X²}, ±3e^{−X²}: H_A(t²u(tj))/t^{11} converges as t → 0.
3. Claim F at the critical scale: energy per period divided by N(x) for x_j = cμ²·g(μj), μ = π/60, four trigonometric shapes g, 0.1 ≤ c ≤ 30: all quotients are between 0.25 and 6.1.
4. Lemma 9(a) for θ = 1.1, 2.0, π/2, 0.6 with f ≠ 0 and complex ζ: |𝔞| agrees with |a(2ξ;q_*)| up to O(t). Step 4a for θ_0 = π/3, k = 2: H_A(x)/t^5 at t = 0.01 grows with ν (57 000, 86 000, 140 000 for ν = 2, 4, 6) and stays above the lower bound of Lemma 9.
5. Step 4b for N = 3, l = 1, A = (y−1)^6(y+1)²(4−y²)²: energy per site/λ^8 = 1.4076 at λ = 0.025; predicted 36·5/128 = 1.40625.
6. Step 4c: energy per site of the pure wave is O(λ^6) if A(±2) = A(±2cos 2θ) = 0 (θ = 5π/17, 13π/40, π/3, π/2, 2π/7), and of the order λ^4 if A(−2) ≠ 0 and 2cos 2θ ≠ −2. Lemma 11 for seven angles, including π/4, π/2, 3π/4, and random U: agreement up to O(λ).

**Remarks.** (1) If A has no zeros in [−2,2], the exponent is not unique (every r ≥ 2 works); the statement of Claim E ("If A has zeros …") is consistent with this. (2) The proof gives a little more: for *every* A an exponent r must satisfy r = μ(±2)+2 at each end point that is a zero, r ≤ μ(x)+2 at each interior zero x, r ≥ μ(x)+2 at each interior zero 2cos θ with θ ∈ πℚ, and r > 4 if there is an interior zero of multiplicity ≥ 4. (3) The statements of Claims A–D and G are in the same statements file; they were seen, but they are not used anywhere.

Finished 29 December 2026, 20:08 (Pacific time).
