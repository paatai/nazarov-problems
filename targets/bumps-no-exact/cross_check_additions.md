Curated by Paata Ivanisvili

# N019: second check of the auditor's additions in `audit_hostile_A.md`

**Checked file:** `audit_hostile_A.md` (SHA-256 begins with 0e34dff88cb66c1d), items F1, F2, F3 with (a′) and (b′), and Section 7, (H1)–(H6). "Target" is `constructor_A.md`, "paper" is `paper/bumps-for-measures/main.tex`.
**Reader:** the blind reconstructor A. **Start:** Tue Dec 29 11:06 AM PST 2026. **End:** Tue Dec 29 11:24:45 AM PST 2026.
**Method:** every step was derived again by hand; the numerical tests in Section 10 are evidence only. **Not checked:** the literature (F5) and the auditor's own programs.

---

## 1. Verdicts

| Item | Verdict | What to change |
|---|---|---|
| F1, counterexample (homogeneous, sufficient, finite for all measures, contains the Orlicz bumps) | **VALID** | – |
| F1, explanation and replacement text | **VALID WITH FIXES** | one sentence of the explanation is false without the monotonicity up to constants, and the heading is misleading; text in 2.3 |
| F2, counterexample | **VALID** | – |
| F3, (μ,dx/Mμ) ∉ 𝓑 for every finite μ ≠ 0 | **VALID** | – |
| F3, the two other examples | **VALID** | a hypothesis on Φ should be named, 4.2 |
| (a′) | **VALID** | – |
| (b′) | **VALID** | – |
| (H1) | **VALID** | optional precision, 6.1 |
| (H2) | **VALID** | say μ,ν ≠ 0, 6.2 |
| (H3) | **VALID WITH FIXES** | nothing is false; four short justifications are missing, text in 7.3 |
| (H4) | **VALID** | mention the axiom of choice, 8 |
| (H5) | **VALID** | it is (a′) and (b′) |
| (H6) | **VALID** | a stronger statement holds for every cube Q with m(Q) > 0, text in 9 |

There is no GAP, and all theorems, examples and proofs asked about are correct. The only incorrect sentence is in the explanation of F1: "What cannot be avoided is the loss of the invariance under *dilations*" is false without the monotonicity up to constants (Example E in 2.2).

---

## 2. F1

### 2.1 The counterexample: VALID

β_Q(σ) = C_A⟨σ⟩_Q·Λ⁰_Q(σ), Λ⁰_Q(σ) = min{ψ₀(ℓ(Q)), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}}, ψ₀ ≥ 1, Σ_k1/ψ₀(2^k) < ∞.

- *It is a bump.* ‖s^{1/2}‖²_{A,Q} ≤ C_A⟨s⟩_Q ≤ C_A⟨σ⟩_Q with C_A ≥ 1 (paper, Lemma 5.1(a)), so both numbers in the minimum are at least 1/C_A.
- *It is finite:* β_Q(σ) ≤ C_Aψ₀(ℓ(Q))⟨σ⟩_Q.
- *It is homogeneous:* neither number in the minimum changes if σ is replaced by tσ. So [tμ,ν/t]_{β,β} = [μ,ν]_{β,β}.
- *(β,β) is sufficient.* Let S be a sparse family in a dyadic lattice and R a cube of the lattice. The sides are powers of 2, and the cubes of one side are disjoint, so Σ_{Q∈S,Q⊂R}σ(Q)/ψ₀(ℓ(Q)) ≤ Σ_kψ₀(2^k)^{−1}σ(R). The terms with the second number are |Q|‖s^{1/2}‖²_{A,Q}, and their sum is at most 2C_Aσ(R) (paper, proof of Lemma 5.3). Since 1/min(x,y) ≤ 1/x+1/y, Σσ(Q)/Λ⁰_Q(σ) ≤ Cσ(R). From here the proof of Theorem 1.3(a) of the paper applies word by word, and Theorem 1.4 of the paper passes from sparse forms to all T_μ. If [μ,ν]_{β,β} < ∞, there are no common atoms.
- *It contains the Orlicz bumps.* The proof of Theorem 1.3(b) of the paper uses only the second number of the minimum.
- *No contradiction with Theorem 3.* For singular σ, β_Q(σ)/⟨σ⟩_Q = C_Aψ₀(ℓ(Q)) → ∞ as ℓ(Q) → 0, as (b) and (b′) require. The bump is not invariant under dilations, so (c) does not apply.

So the sentence of the target "By Theorem 3 this cannot be avoided either" (about the change under (μ,ν) → (tμ,ν/t)) is false. I overlooked this in Section 8.3 of `blind_reconstruction_A.md`.

### 2.2 The explanation in F1 needs the monotonicity

"What cannot be avoided is the loss of the invariance under *dilations*" and the heading "*No dilation-invariant bump*" are not correct as they stand. First, the Orlicz bumps are dilation-invariant and sufficient; they are only infinite for singular measures. Second, without the third property in Theorem 3(c) one can keep the invariance and have finite values for all point masses:

**Example E.** Let Φ be a Young function with ∫^∞dt/Φ(t) < ∞ and c_Φ = max{t: Φ(t) ≤ 1}. Let t₀ = (½,…,½), F(t₀) = 1 and F(t) = max{1,|t−t₀|^{−1}} for t ∈ [0,1)ⁿ, t ≠ t₀. For Q = z_Q+[0,ℓ(Q))ⁿ put

β_Q(σ) = c_Φ‖s‖_{Φ,Q} if σ = s dx on Q;  β_Q(σ) = c|Q|^{−1}F((a−z_Q)/ℓ(Q)) if σ = cδ_a on Q;  β_Q(σ) = ∞ in all other cases.

*This β is a homogeneous and local bump, it has the invariance under translations and dilations of Theorem 3(c), it coincides with the Orlicz bump on densities, (β,β) is sufficient, and β_Q(δ_a) < ∞ for every cube Q and every a ∈ Q.*

*Proof.* Only the sufficiency needs a proof. Let μ,ν ≠ 0 and [μ,ν]_{β,β} < ∞. On every large cube Q both measures are positive, so β_Q(μ) and β_Q(ν) are finite, and each of the two measures is, on Q, either absolutely continuous or a multiple of a point mass. Since this holds for all large cubes, μ is absolutely continuous or μ = cδ_a. Suppose that μ = cδ_a. Let Q⁰ be a cube with centre a and side ℓ, so large that ν(int Q⁰) > 0, and let K ⊂ int Q⁰ be compact with ν(K) > 0. For small η > 0 the cube Q_η = Q⁰+ηe₁ contains a and K. The relative position of a in Q_η is t₀−(η/ℓ)e₁, so β_{Q_η}(μ)β_{Q_η}(ν) ≥ cℓ^{−n}(ℓ/η)·ν(K)ℓ^{−n} → ∞ as η → 0. This is a contradiction. The same argument applies to ν. So both measures have densities that satisfy the Orlicz condition for Φ, and (μ,ν) ∈ 𝓑 by the Orlicz bump theorem (paper, Theorem 1.3). ∎

So the third property of Theorem 3(c) is essential, and the text has to name it. (Theorem 3(c) itself is correct.)

A smaller point: "it contains the Orlicz bumps" means that for given Φ₁, Φ₂ one takes A = A₁+A₂ as in Theorem 1.3(b) of the paper; one fixed A does not serve all Young functions.

### 2.3 Text to copy (instead of the replacement text in F1)

"*The price of the invariance under dilations.* The Orlicz bumps are homogeneous and invariant under translations and dilations. Let (β,β) be sufficient, and let β be dominated by the supremum norm on bounded densities, invariant under translations and dilations, and monotone up to constants (the third property in Theorem 3(c)). Then β_Q(δ_a) = ∞ for every cube Q and every interior point a of Q (Theorem 3(c)). If β is moreover homogeneous and local, then β_Q(m) = ∞ for the Cantor measure m and every cube Q with m(Q) > 0 (Theorem 3(d) and (d′)). Homogeneity alone is no obstacle. For given Φ₁, Φ₂ in the Orlicz condition and A = A₁+A₂ the bump C_A⟨σ⟩_Qmin{ψ₀(ℓ(Q)), ⟨σ⟩_Q/‖s^{1/2}‖²_{A,Q}}, where ψ₀ ≥ 1 and Σ_k1/ψ₀(2^k) < ∞, is homogeneous, finite for all measures and sufficient, and the Orlicz condition implies the condition with this bump; but this bump is not invariant under dilations. The monotonicity up to constants cannot be omitted either: there is a homogeneous, local, sufficient bump that is invariant under translations and dilations, coincides with an Orlicz bump on densities, and is finite for all point masses in all cubes."

(The last sentence is Example E; delete it if the example is not used. (d′) is in Section 9; without it write "every cube Q ⊃ [−1,2)ⁿ".)

---

## 3. F2: VALID

σ₀ = Σ_{k∈ℤⁿ}|k|^{2n}δ_k is locally finite and singular. For Q = [−R,R)ⁿ, R ≥ 1, σ₀(Q) ≥ c(n)R^{3n}, so ⟨σ₀⟩_Q ≥ c(n)R^{2n}. If ν ≠ 0, then ν(Q) ≥ c > 0 for large R, and ⟨σ₀⟩_Q⟨ν⟩_Q ≥ c(n,ν)Rⁿ → ∞. So [σ₀,ν]_{β,γ} = ∞ for all bumps and all ν ≠ 0. If β is changed only at the measure σ₀, the numbers [μ,ν]_{β,γ} change only for μ = σ₀, and for ν ≠ 0 they are ∞ before and after; for ν = 0 the pair is in 𝓑. So the pair stays sufficient, γ is unchanged, and β_Q(σ₀) = ⟨σ₀⟩_Q for all Q. The proposed wording is correct. (The example in 8.3 of `blind_reconstruction_A.md` is of the same kind; this one is simpler.)

The existence of one sufficient pair with γ_Q(u dx) ≤ C sup_Qu is needed; every Orlicz bump with ∫^∞dt/Φ(t) < ∞ gives one.

---

## 4. F3, the first three points: VALID

### 4.1 (μ,dx/Mμ) ∉ 𝓑 for every finite μ ≠ 0

- v = 1/Mμ is locally bounded and positive a.e., so v dx is a measure without atoms.
- *Lower bound of the transform.* Let μ(B(0,ρ)) ≥ m/2, f = 1_{B(0,ρ)}, |x| ≥ 2ρ. For |y| ≤ ρ we have (x−y)·x/|x| ≥ |x|/2 and |x−y| ≤ 3|x|/2. So the vector V(x) = ∫(x−y)|x−y|^{−n−1}f(y)dμ(y) satisfies |V(x)| ≥ V(x)·x/|x| ≥ (m/2)(|x|/2)(3|x|/2)^{−n−1} = c(n)m|x|^{−n}.
- *Truncation.* If |x| ≥ max(2ρ,4δ), then |x−y| ≥ |x|/2 ≥ 2δ, so the truncated transforms agree with V at x.
- *Upper bound of Mμ.* |{Mμ > λ}| ≤ 3ⁿm/λ, and with λ = C(n)mR^{−n} this is at most half of |{R < |x| < 2R}|.
- *Conclusion.* The integral of |V|²/Mμ over {R < |x| < 2R} is at least c(n)(mR^{−n})²·Rⁿ·Rⁿ/m = c(n)m for every R ≥ max(2ρ,4δ). So for every δ > 0 the sum over R = 2^j diverges, and at least one of the n truncated Riesz transforms does not even map f into L²(v dx), while ‖f‖²_{L²(μ)} ≤ m.

So for finite μ ≠ 0 the statement of Theorem 3(a) is true without a singular part, and (b) follows for every finite μ ≠ 0 with the proof of the target. Correct. For infinite μ the singular part matters: for μ = dx we have Mμ = 1 and (dx,dx) ∈ 𝓑.

### 4.2 The two examples

- *Orlicz norm and μ = 1_{[0,1)ⁿ}dx.* ‖1_{[0,1)ⁿ}‖_{Φ,Q} = 1/Φ^{−1}(|Q|) for Q ⊃ [0,1)ⁿ, so the quotient is |Q|/Φ^{−1}(|Q|). It is unbounded if and only if Φ(t)/t is unbounded. *Add:* "for a Young function with ∫^∞dt/Φ(t) < ∞ (then Φ(t)/t → ∞)".
- *Small cubes.* β_Q(σ) = ⟨σ⟩_Q for ℓ(Q) ≤ 1 and ∞ for ℓ(Q) > 1; γ_Q = the L^∞ norm for locally bounded densities and ∞ otherwise. These are bumps. If μ ≠ 0 ≠ ν, a cube with ℓ(Q) > 1 and μ(Q)ν(Q) > 0 gives [μ,ν]_{β,γ} = ∞. So the pair is sufficient, and it satisfies the hypothesis on γ. Correct.

---

## 5. (a′) and (b′) (= H5): VALID

**(a′).** B is a bounded open set, and v is bounded on B, because Mμ ≥ ⟨μ⟩_{Q₀} > 0 on B for a cube Q₀ ⊃ B with μ(Q₀) > 0. v_B ≤ v gives ⟨μ⟩_Qsup_Qv_B ≤ 1. For μ_sing-a.e. x ∈ B the proof of Theorem 3(a) gives cubes Q_j ∋ x that shrink to x with ⟨μ⟩_{Q_j}⟨v⟩_{Q_j} ≥ c(n) > 0; for large j they lie in the open set B, so ⟨v_B⟩_{Q_j} = ⟨v⟩_{Q_j}. Since μ_sing(B) > 0, Theorem 2 shows (μ,v_Bdx) ∉ 𝓑. The hypothesis Mμ(x) < ∞ for some x is used in the proof of (a); (a′) contains it by "μ as in (a)".

**(b′).** Suppose that the last supremum is B₀ < ∞ for one ε. In [μ,v_Bdx]_{β,γ} only cubes with μ(Q) > 0 and ∫_Qv_B dx > 0 occur; they meet B. (Conversely, if Q ∩ B ≠ ∅, then |Q ∩ B| > 0, because Q is half-open and B is open.) We have 0 < inf_QMμ < ∞ if μ(Q) > 0.
- ℓ(Q) < ε: β_Q(μ) ≤ B₀inf_QMμ and γ_Q(v_Bdx) ≤ C_γsup_Qv_B ≤ C_γ/inf_QMμ. The product is at most B₀C_γ.
- ℓ(Q) ≥ ε: β_Q(μ) ≤ S_ε := the first supremum, and γ_Q(v_Bdx) ≤ C_γsup_Bv = C_γ/inf_BMμ < ∞.

So (μ,v_Bdx) ∈ 𝓑 by sufficiency, against (a′). Correct. For a given ε only the hypothesis for the same ε is used. The two comments are correct, too: by (3) of the target sup{⟨μ⟩_Q: ℓ(Q) ≥ ε, Q ∩ B ≠ ∅} < ∞, so ⟨μ⟩_Qψ(⟨μ⟩_Q) satisfies the hypothesis if tψ(t) is bounded on bounded sets; and for the bump in 4.2 the hypothesis fails and the conclusion fails for ε ≤ 1.

*Optional addition:* "In particular sup{β_Q(μ)/⟨μ⟩_Q: ℓ(Q) < ε, Q∩B ≠ ∅, μ(Q) > 0} = ∞ for every ε > 0."

*Text to copy for "What is proved" (3) (it joins F1, F2, F3, F7):* "Let (β,γ) be a sufficient pair of bumps, and let γ be dominated by the supremum norm on bounded densities (all Orlicz bumps are). Let μ be a measure with μ_sing ≠ 0 whose maximal function is not identically infinite. Then β_Q(μ)/⟨μ⟩_Q is unbounded. (For finite μ this is true also without a singular part, because of the large cubes.) If B is a ball with μ_sing(B) > 0, and if for every ε > 0 the numbers β_Q(μ) are bounded for the cubes with ℓ(Q) ≥ ε that meet B, then β_Q(μ)/⟨μ⟩_Q is unbounded on the cubes with ℓ(Q) < ε that meet B, for every ε > 0. If β is in addition invariant under translations and dilations and monotone up to constants, then β_Q(δ_a) = ∞ for every interior point a of Q; if it is also homogeneous and local, then β_Q(m) = ∞ for the Cantor measure m and every cube Q with m(Q) > 0."

---

## 6. (H1) and (H2)

### 6.1 (H1): VALID

*Step 1.* If there is no C₁ for β^α and μ°, there are α_j and Q_j with β^{α_j}_{Q_j}(μ°) > j³P_{Q_j}(μ°), so 0 < P_{Q_j}(μ°) < ∞. Lemma 1 of the target gives one measure τ with (μ°,τ) ∈ 𝓑 and γ_{Q_j}(τ) ≥ t_j/|Q_j| for every bump γ. By Φ_α(a,b) ≥ ab (also for a = ∞, because b > 0) the supremum for (μ°,τ) is at least j³P_{Q_j}(μ°)·t_j/|Q_j| = j for every j, a contradiction. The bound depends on the whole family, not on α. The same for γ^α and ν°. By Lemma 2 of the target β^α_Q(μ°)γ^α_Q(ν°) ≤ C₃ for all α and all Q with μ°(Q)ν°(Q) > 0, and both factors are finite and positive.

*Step 2.* The integers R_j can be chosen one after the other such that (b_ia_j+b_ja_i)(|R_i−R_j|−½)^{−2n} ≤ 4^{−j} for all i < j; so the off-diagonal part is of Hilbert–Schmidt type for every kernel with |K| ≤ C_K|x−y|^{−n}. The diagonal part has the square of the norm at most sup_jb_ja_j4ⁿC_K² ≤ 4ⁿC_K²C₃. So (μ,ν) ∈ 𝓑. The unit cube x_j+[−¼,¾)ⁿ contains only the atoms x_j and x_j+e/2, because R_j is an integer; the averages are a_j and b_j. Monotonicity gives a value ≥ Φ_{α_j}(a_j,b_j) ≥ j. Contradiction.

(i) and (ii) follow. (iii): the averages on these cubes are equal to a_j, b_j, so F(a_j,b_j) ≥ j is enough, also if F takes the value ∞ (then take the same a, b for all j). If F is bounded on every set {ab ≤ C}, then the condition follows from A₂, and A₂ is not sufficient (paper, Theorem 1.1(b)). Correct.

*Optional precision:* "Suprema are taken over the cubes with μ(Q)ν(Q) > 0; a_j, b_j ∈ (0,∞); the R_j are different positive integers. For a family of conditions that are not uniform in α apply (i) to each α separately."

### 6.2 (H2): VALID

- *Chain.* ℓ(R_j) ≥ 2^jℓ and ℓ(R_j) < 6·2^jℓ. So ℓ(R_{j+3})/ℓ(R_j) > 8/6 > 1, and it is a power of 2, hence at least 2. Both cubes contain Q, so in one lattice they are nested. In a chain with |R′| ≥ 2ⁿ|R| for consecutive cubes, the smaller cubes cover at most the part 2^{−n} ≤ ½ of each cube. So finite parts are sparse, and there are 3·2ⁿ chains.
- *Lower bound of the kernel.* Let j be the least index with x,y ∈ 2^jQ. If j ≥ 1, then max(|x−c|_∞,|y−c|_∞) ≥ 2^{j−2}ℓ. So 2^jℓ ≤ 4(ℓ+|x−c|+|y−c|) in all cases, and |R_j|^{−1} ≥ (24(ℓ+|x−c|+|y−c|))^{−n}. So c(n) = 24^{−n}.
- *Product.* (ℓ+a)(ℓ+b) ≥ ℓ(ℓ+a+b) for a,b ≥ 0. With f = g = w1_{B(0,r)} the double integral is at least ℓⁿ‖f‖²_{L²(μ)}‖g‖²_{L²(ν)}, both norms are finite, and for large r they are positive if μ,ν ≠ 0. As r → ∞, ‖f‖² → P_Q(μ)/|Q| and ‖g‖² → P_Q(ν)/|Q|. So P_Q(μ)P_Q(ν) ≤ (24ⁿ·3·2ⁿN)².
- *A multiple of P is a bump:* ℓ+|x−c| ≤ (1+√n)ℓ on Q.

*Text to copy:* "Let (μ,ν) ∈ 𝓑, μ,ν ≠ 0. Then P_Q(μ) and P_Q(ν) are finite and P_Q(μ)P_Q(ν) ≤ C(n)N² for all Q." and "… by Lemma 1 it is the largest necessary bump on porous measures, up to a constant that depends on the measure and on the pair of bumps." (If ν = 0, P_Q(μ) can be ∞.)

So the assertion of Lemma 1 is sharp for porous measures. This is worth a sentence in the text.

---

## 7. (H3): VALID WITH FIXES

I judge the text on its own. No statement in it is false, and the proof is complete up to four short justifications. The proof is different from that of Theorem 1′ in `blind_reconstruction_A.md`.

### 7.1 Line by line

- *Blocks, n = 1.* |C_K| = 2^{−K}, so ∫u_K = 1 and u_K(I) = 2^{−k} for I ∈ C_k, k ≤ K. For k < K the gap J_I does not meet C_K, and h_K′ ≤ −2^{−k}/4^{−2k} = −8^k on J_I. So h_K(z_I^−)−h_K(z_I^+) ≥ 2^k/4, and the choice of z_I is possible (it may depend on K; this does no harm). *n ≥ 2.* ∫u_K = 1. Correct.
- *Growth of u_K.* For b^{−K} ≤ ρ the proof of the target applies. For ρ < b^{−K} it does not apply for n = 1, because u_K is not the Cantor measure; one needs u_K ≤ 2^K. **Fix 1.**
- *Growth of v_K.* The balls have radii; since dist(z_I,E_K) ≥ b^{−k}/8 and the radius is ε₀b^{−k} ≤ b^{−k}/16, a ball that meets B(x,ρ), ρ ≥ ½dist(x,E_K), satisfies b^{−k}/16 ≤ 3ρ, and the counting of the target gives Cρ^{2n−s}. Correct, uniformly in K. So Lemma 2 of the target applies with a constant that does not depend on K.
- *Lower bound.* n = 1: |h_K′| ≤ C8^k on B_I, because dist(B_I,C_K) ≥ 4^{−k}/16 and u_K(B(z,r)) ≤ Cr^{1/2}; so |h_K| ≥ 2^k(1/8−Cε₀) on B_I. n ≥ 2: the kernel is positive, and for y over I the integrand is at least c2^{−k}2^{k(n+1)}; this gives c2^k. The sum over the balls of one generation is ≥ c, and there are K generations. Correct.
- *Hole.* S = Q ∩ B(a,κℓ/2) has positive measure, since Q is half-open and a ∈ Q. Every x ∈ S has distance ≥ κℓ/2 from supp σ; (1) of the target and the Cauchy–Schwarz inequality give the claim. Correct.
- *Flat.* ‖σf1_{3Q}‖²_{L²(dx)} ≤ ‖σ‖_{L^∞(3Q)}∫f²dσ, the truncated operators are uniformly bounded on L²(dx) (paper, Lemma 3.1), and for x ∈ Q, y ∉ 3Q we have |x−y|_∞ ≥ (2/3)|y−c_Q|_∞ ≥ ℓ. Correct. This is the only place where cancellation is used. A depends on n and on χ. **Fix 4.**
- *u_K: flat or hole.* The claim is correct, but it is only asserted. Flatness needs a lower bound of P_Q(u_K), and C₂ has to be so large that k ≤ K in the porosity proof. **Fix 2.**
- *v_K: distances.* n = 1: each closed ball lies in its own gap, and B_I has distance ≥ (1/8−ε₀)4^{−k} from the complement of J_I. n ≥ 2: neighbours of the same generation have distance ≥ (1−2ε₀)2^{−k}, those of the generations k′ > k have distance ≥ (½−3ε₀/2)2^{−k}, those of the generations k′ < k have distance ≥ (½−2ε₀)2^{−k′}. All are ≥ b^{−k}/16 for ε₀ ≤ 1/16. Correct.
- *v_K: flat or hole.* 3Q lies within the distance 3√nℓ(Q) of a point of B_I, so c₂ = 1/(64√n) works, independently of ε₀. If no ball that meets Q satisfies ℓ(Q) ≤ c₂b^{−k}, then b^{−k} < ℓ(Q)/c₂ for the balls that meet Q, and for another ball at distance ≤ ℓ(Q) from Q the distance to B_{I′} gives b^{−k} ≤ 16(1+√n)ℓ(Q). So C₃ = max(1/c₂,16(1+√n)) does not depend on ε₀. The porosity of the target holds for all sizes of Q, for the whole set C (or E) and all centres of all generations, and for each choice of z_I ∈ {z_I^±}; so it gives a. The balls at distance > ℓ(Q) from Q are harmless. The order of the constants is κ, c₂, C₃, then ε₀, then A₁. There is no circle. Correct; the flatness needs again a lower bound of P_Q. **Fix 2.**
- *Lemma 1 for weights.* τ_{Q_j} is a probability measure on S_j ⊂ Q_j, so τ(Q_j) ≥ t_j and the product is ≥ j. Σ_jt_j‖T_{σ,δ}f‖²_{L²(τ_{Q_j})} ≤ AC_T²Σ_jj^{−2}‖f‖². If S_j meets B(0,R), then in the case of a hole ℓ(Q_j) ≤ 2(R+|x₀|)/κ, and in the flat case ℓ(Q_j) ≤ C; so the centres are bounded, too, t_j ≤ Cj^{−2}, and the density Σt_j|S_j|^{−1}1_{S_j} is locally integrable. The adjoint argument is correct, since C_{T*} = C_T. Correct.
- *Gluing.* For the block nearest to c_Q the two bounds are correct (the blocks have mass at most 4/3). For the other blocks |c_Q−p_K| ≥ ½|p_K−p_{K₀}| ≥ c(16n)^K, p_K = (16n)^Ke₁. The number of K with (16n)^K ≤ ℓ is at most C(1+log(2+ℓ)), each of them adds at most Cℓ^{−n}, and the others add a geometric series. The mixed terms are at most ℓ^{−n}·ℓⁿ(1+log(2+ℓ))(1+ℓ)^{−2n} ≤ C. Correct.
- *Test measures for the glued weights.* The smallest gap occurs for n = 1 between the blocks near 16 and 256; if ℓ ≤ 100 and Q meets one of them, the other has distance > 100 from Q. So the other blocks do not meet 3Q. Their part of T_{σ,δ}f has to be mentioned. **Fix 3.** For ℓ > 100: n ≥ 2, the supports lie in {|x_n| ≤ 1}, and the projection of Q to the x_n-axis, an interval of length ℓ, contains a point a_n with |a_n| ≥ ℓ/4. n = 1: if the lower end h of Q is < −ℓ/4, then h ∈ Q has distance > ℓ/4 from all blocks, which lie in (0,∞). Otherwise let U = [h₀,h₀+ℓ/2) be the upper half of Q, h₀ ≥ ℓ/4 > 25: U meets at most one block, since the positions grow by the factor 16 and (3h₀+1)/(h₀−1) < 16; the blocks that do not meet U have distance ≥ ℓ/8 from the middle half of U; so there is a point at distance ≥ cℓ from all blocks. Correct.
- *Conclusion.* f = the indicator function of the K-th block, ‖f‖_{L²(u dx)} = 1. Correct. A pair that is necessary for 𝓑 is necessary for weights, since 𝓑 contains the pairs of weights with this property. Correct.

### 7.2 Remarks

- u and v are locally bounded, but the measures u dx and v dx are infinite. So (H3) does not give *finite* measures as in Theorem 1. Theorem 1′ gives finite measures with bounded supports. On the other hand one cannot have both densities bounded: if u,v ∈ L^∞, then ‖T_δ(uf)‖_{L²(v dx)} ≤ CC_T‖v‖_∞^{1/2}‖u‖_∞^{1/2}‖f‖_{L²(u dx)}, so (u dx,v dx) ∈ 𝓑.
- (H3) uses the necessity also for pairs that are not Hilbert–Schmidt pairs (the flat case). So it does not give the remark that necessity for Hilbert–Schmidt pairs is enough; Theorem 1′ does.
- With this check (H3) has been read by its author and by a second reader. Theorem 1′ has been read only by its author, who is the reader of this file. For a final text (H3) with the fixes is at present the safer source for "no exact bump for weights".

### 7.3 Text to copy

**Fix 1** (after "uniformly in K: … v_K(B(x,ρ)) ≤ Cρ^{2n−s} for ρ ≥ ½dist(x,E_K)"): "For n = 1 and ρ < 4^{−K} the first bound follows from u_K ≤ 2^K: u_K(B(x,ρ)) ≤ 2^{K+1}ρ ≤ 2ρ^{1/2}. For n ≥ 2 we have u_K(B(x,ρ)) ≤ (2ρ)^{n−1} for all ρ > 0. For the second bound note that dist(z_I,E_K) ≥ b^{−k}/8, so that a ball B_I that meets B(x,ρ) satisfies b^{−k} ≤ 48ρ if ε₀ ≤ 1/16."

**Fix 2** (after "Q has a hole otherwise"): "Indeed, let C₂ = 8 for n = 1 and C₂ = 4 for n ≥ 2. If Q meets E_K and ℓ(Q) ≤ C₂b^{−K}, then |3Q∩E_K| ≥ c(n)|Q|, and hence P_Q(u_K) ≥ c(n)2^K = c(n)‖u_K‖_∞. If ℓ(Q) > C₂b^{−K} and n = 1, then 4^{−K} < ℓ(Q)/8 ≤ |Q′|/4 in the porosity proof, so k ≤ K, and the gaps of the generations < k do not meet C_K. If ℓ(Q) > C₂b^{−K} and n ≥ 2, then E_K lies in a slab of thickness 2^{−K} < ℓ(Q)/4, and Q contains a point at distance ≥ 3ℓ(Q)/16 from it. In the same way |3Q∩B_I| ≥ c(n,ε₀)|Q| if Q meets B_I and ℓ(Q) ≤ c₂b^{−k}; if 3Q meets no other ball, then ‖v_K‖_{L^∞(3Q)} ≤ A₁P_Q(v_K)."

**Fix 3** (after "and the claim for this block applies"): "The other blocks do not meet 3Q, and |x−y| ≥ c(ℓ(Q)+|y−c_Q|) for x ∈ Q and y in another block. So their part of T_{σ,δ}f is estimated by the Cauchy–Schwarz inequality, as for f supported outside of 3Q; and P_Q of the block is at most P_Q(σ)."

**Fix 4:** "A = A(n,χ)" instead of "A = A(n)".

---

## 8. (H4): VALID

- *Cardinality.* A locally finite Borel measure on ℝⁿ is determined by its values on the countably many half-open boxes with rational corners. So there are at most continuum many pairs. If (μ,ν) ∉ 𝓑, then μ,ν ≠ 0, and all large cubes satisfy μ(Q)ν(Q) > 0; these are continuum many.
- *Recursion.* Well-order 𝓝 such that every element has fewer than continuum many predecessors. At each step fewer than continuum many cubes have been used, so a new admissible cube exists. The map (μ₀,ν₀) ↦ Q(μ₀,ν₀) is injective, so a cube Q determines at most one pair, and the definition of γ¹_Q and β²_Q is consistent.
- *The minimum.* β¹_Q(μ)γ¹_Q(ν) = ⟨μ⟩_Qγ¹_Q(ν) is ∞ only if Q = Q(μ₀,ν₀) and ν = ν₀; β²_Q(μ)γ²_Q(ν) = β²_Q(μ)⟨ν⟩_Q is ∞ only if Q = Q(μ₀,ν₀) and μ = μ₀. So both are ∞ only for the pair (μ₀,ν₀) itself. In all other cases the minimum is ⟨μ⟩_Q⟨ν⟩_Q. For (μ,ν) ∈ 𝓑 the supremum is finite, because A₂ is necessary; for (μ,ν) ∈ 𝓝 it is ∞.

*Text to copy:* add "(by the axiom of choice)" after "By transfinite recursion", and "The equivalence holds for all pairs of measures: if there is a common atom, the minimum is at least ⟨μ⟩_Q⟨ν⟩_Q, which is unbounded."

The conclusion drawn from (H4) is correct: Theorem 1 is about conjunctions of product conditions and fails for alternatives in each cube. (The example in F4 for "some member of the family" is correct, too.)

---

## 9. (H6): VALID, and a stronger statement

*Check.* Let 0 < ϑ ≤ 1, B_ϑ = β_{[−ϑ,1+ϑ)ⁿ}(m) < ∞. If Q meets G and ℓ(Q) ≤ ϑ4^{−k}, then in each coordinate q > g−ϑ4^{−k} and q+ℓ(Q) ≤ g+(1+ϑ)4^{−k}; so Q ⊂ G_ϑ. Two cubes of 𝒢_k have distance ≥ 2·4^{−k} > ϑ4^{−k} in one coordinate, so G_ϑ contains no other mass, and β_{G_ϑ}(m_∞) = 2^{−kn}4^{kn}B_ϑ. ℓ(G_ϑ)/ℓ(Q) < 4(1+2ϑ)/ϑ ≤ 12/ϑ bounds the number of steps. Mm_∞ ≥ ⟨m_∞⟩_{G_ϑ} = (1+2ϑ)^{−n}2^{kn} on Q. So β_Q(m_∞) ≤ C(ϑ)B_ϑ inf_QMm_∞ for all Q with m_∞(Q) > 0, against (b). If int Q ⊃ [0,1]ⁿ, then Q ⊃ [−ϑ,1+ϑ)ⁿ for some ϑ, and the third property gives β_Q(m) = ∞. Correct.

*Text to copy (it replaces (H6) and needs only (d) as it stands):* "**(d′)** *Let β be as in (d). Then β_Q(m) = ∞ for every cube Q with m(Q) > 0.* Proof. The faces of the cubes are m-null sets, because the one-dimensional Cantor measure has no atoms. So m(int Q) > 0, and there are a point x ∈ supp m∩int Q and a cube G = 4^{−j}(i+[0,1]ⁿ) ∋ x of the j-th step of the construction of C×…×C with G₃ = 4^{−j}(i+[−1,2)ⁿ) ⊂ Q. The other cubes of the j-th step do not meet G₃. So m = 2^{−jn}m^{λ,b} on G₃ with λ = 4^{−j}, b = 4^{−j}i, and locality, homogeneity and invariance give β_{G₃}(m) = 2^{−jn}4^{jn}β_{[−1,2)ⁿ}(m) = ∞ by (d). The third property, used finitely many times, gives β_Q(m) = ∞. ∎"

This is the true analogue of (c): in (c) the condition "a is an interior point of Q" is δ_a(int Q) > 0.

---

## 10. Numerical tests (evidence only)

Programs in `code_blind_A/`, one process each, no violation found.

1. `check_additions.py`. *F3, n = 1:* (1/m)∫_{R<|x|<2R}|H(fμ)|²dx/Mμ tends to 1.386 (= 2 log 2) for the Lebesgue measure on [0,1], for random atoms and for one atom. *(H2), n = 1, 2:* for 3000 random atomic pairs P_Q(μ)P_Q(ν) is at most 0.10 (n = 1) and 0.02 (n = 2) times the bound (24ⁿ·norm of the chain form)² of 6.2. *(H3), n = 1, ε₀ = 1/64:* for every tested Q with σ(Q) > 0 the number min{ℓ(Q)/hole, ‖σ‖_{L^∞(3Q)}/P_Q(σ)} is at most 5.9 for u_K and 8.8 for v_K, K = 2,…,7, with saturation in K; sup P_Q(u_K)P_Q(v_K) = 7.5, 8.0, 9.5, 10.3, 10.6, 10.6; for the glued weights the supremum is 10.1. *(H6):* 20000 random cubes in exact arithmetic.
2. `check_additions_n2.py`. *(H3), n = 2, ε₀ = 1/40, K = 2,…,7:* the same number is at most 3.9 for u_K and 3.8 for v_K; the largest value found for P_Q(u_K)P_Q(v_K) is 0.50, without growth from K = 5 on. (The auditor did not test the alternative "flat or hole" for n = 2.)
3. `check_example_E.py`. *Example E, n = 2:* invariance, homogeneity, finiteness, the blow-up of the product for cubes whose centre tends to the atom, and the failure of the third property.
