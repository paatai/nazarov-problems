# Paper audit 2 — `paper/schwartz-interpolation/`

Referee: paper auditor 2 (independent of paper auditor 1). Audited files: `main.tex` md5 9390415e68e3c63ea84512611eef34ff,
`main.pdf` md5 9ccda7cb32ce3cac9aecbebf48350344 (checked at the start of the audit). Standards: `targets/ROLES.md`.
No git write command was run; `main.tex` and `main.pdf` were not edited. Scratch files are in `/tmp/audit2/` and
`paper/schwartz-interpolation/code_audit2/`.

Status of this file: **in progress** (saved incrementally).

---

## Part 1. Independent derivations of items 3, 4, 5, 8, 11, 13 of `STATUS.md`

Protocol: for each item I read only the statement in `main.tex`, wrote the derivation below, and only then read the paper's
proof and compared (the comparison is in a separate subsection after each derivation).

### Item 3 — Proposition 9.1 (my derivation, written before reading the paper's proof)

Statement read: line 858–860. Setting (lines 846–848): 𝒟 = smooth functions on ℝ vanishing outside [0,2π]; Gf = (f̂(n))_{n∈ℤ}
with f̂(n) = (2π)^{-1}∫_0^{2π} f e^{-inx}; 𝔰(ℤ) with ‖y‖_s² = Σ⟨n⟩^{2s}|y_n|², s ∈ ℕ₀; H₀^s = closure of 𝒟 in H^s(ℝ),
‖f‖_{H^s}² = Σ_{j≤s}‖f^{(j)}‖².

1. *Gu_N is finitely supported.* sin(x/2) = (e^{ix/2} − e^{-ix/2})/(2i), so
   sin^{2N}(x/2) = (−4)^{-N} Σ_{k=0}^{2N} C(2N,k)(−1)^k e^{i(N−k)x}, a trigonometric polynomial of degree N. Hence
   Gu_N(n) = (−1)^n 4^{-N} C(2N, N+n) for |n| ≤ N and Gu_N(n) = 0 for |n| > N.
2. *u_N ∈ H₀^{2N}.* Near 0, sin^{2N}(x/2) = (x/2)^{2N}(1 + O(x²)); also u_N(2π − y) = u_N(y). So the one-sided derivatives of
   order ≤ 2N−1 of the smooth function sin^{2N}(x/2) vanish at 0 and 2π, hence u_N ∈ C^{2N−1}(ℝ), u_N^{(2N−1)} is Lipschitz and
   u_N^{(2N)} = 1_{[0,2π]}·(d/dx)^{2N} sin^{2N}(x/2) ∈ L². So u_N ∈ H^{2N}(ℝ) with support in [0,2π]. Every such function lies
   in the closure of 𝒟: contract the support, f_λ(x) = f(π + (x−π)/λ), λ ↑ 1, which converges in H^{2N} (continuity of
   dilations), then mollify with radius < (1−λ)π. So u_N ∈ H₀^{2N}.
3. *u_N ∉ 𝒟.* The (2N)-th derivative jumps at 0: its right limit is (2N)!·2^{-2N} ≠ 0 and its left limit is 0.
4. *q_s is not a norm.* Let y = Gu_N ∈ 𝔰(ℤ). If y = Gf with f ∈ 𝒟, then f and u_N are continuous on [0,2π] with the same
   Fourier coefficients, so f = u_N, contradicting 3; hence Qy ≠ 0. Choose f_j ∈ 𝒟 with f_j → u_N in H^{2N}. By the upper frame
   bound at level s ≤ 2N (paper's (a): ‖Gf‖_s² ≤ C_s‖f‖²_{H^s} on H₀^s), ‖y − Gf_j‖_s → 0, so q_s(Qy) = 0 for all s ≤ 2N.
   Given s, take N ≥ s/2: q_s vanishes at Qy ≠ 0. So no q_s is a norm.
5. *No (DN), not complemented.* (q_s) is a fundamental system of 𝔰(ℤ)/X_CR (quotient seminorms of a fundamental system).
   Every continuous seminorm ρ satisfies ρ ≤ C q_s for some s, hence ρ(Qy_N) = 0 for the element of step 4 with 2N ≥ s; so the
   quotient has no continuous norm. A space with (DN) has a continuous norm (remark after Definition 2.1, with Lemma 2.2), so
   the quotient lacks (DN). If X_CR were complemented with projection P, Q|_{ker P} would be an isomorphism of the closed
   subspace ker P ⊂ 𝔰(ℤ) onto the quotient, and ‖·‖_0 restricted to ker P would be a continuous norm on it — impossible. (Or:
   𝔰(ℤ) has (DN), (DN) passes to closed subspaces and isomorphic copies, as in Remark 4.7.)

Result: the statement is correct. (Remark: for s = 0, q_0 ≡ 0 since G maps L²(0,2π) onto ℓ²(ℤ).)

### Item 4 — Proposition 9.2 (my derivation, written before reading the paper's proof)

Statement read: lines 870–876.

1. *u ∈ H¹_0, u ∉ H²(ℝ).* u is continuous, u(0) = u(2π) = 0, u′ = cos x·1_{[0,2π]} ∈ L²; so u ∈ H¹(ℝ) with support in [0,2π],
   hence u ∈ H¹_0 (closure argument of item 3, step 2). u′ jumps by 1 at 0, so u ∉ H²(ℝ).
2. *Upper bound.* Gu = (2i)^{-1}(e_1 − e_{−1}). With the decomposition Gu = 0 + Gu,
   K(τ, Gu) ≤ τ‖Gu‖_{ℓ²(⟨n⟩⁴)} = τ(2·¼·⟨1⟩⁴)^{1/2} = τ(2·¼·4)^{1/2} = √2 τ.
3. *Lower bound.* Let u = u₀ + u₁, u₀ ∈ H¹_0, u₁ ∈ H²_0, and put B = ‖u₁‖_{H²}. Since H² ↪ C¹ and every f ∈ 𝒟 has f′(0) = 0,
   u₁′(0) = 0 and |u₁′(x)| = |∫_0^x u₁″| ≤ x^{1/2}B. If τB ≥ ¼τ^{1/2} the sum ‖u₀‖_{H¹} + τB is ≥ ¼τ^{1/2}. Otherwise
   B < ¼τ^{−1/2}, and for 0 < x < τ ≤ 1: |u₀′(x)| ≥ cos x − x^{1/2}B ≥ cos 1 − ¼ > 0.29. Hence
   ‖u₀‖_{H¹} ≥ ‖u₀′‖_{L²(0,τ)} ≥ 0.29 τ^{1/2} ≥ ¼τ^{1/2}. Taking the infimum, K(τ, u; H¹_0, H²_0) ≥ ¼τ^{1/2} for 0 < τ ≤ 1.
4. *Consequences.* (1,2)-K-closedness would give ¼τ^{1/2} ≤ C√2τ for all τ ∈ (0,1], false as τ → 0; any admissible constant at
   the point τ is ≥ τ^{−1/2}/(4√2).

Result: the statement is correct, with room in the constant (cos 1 − ¼ ≈ 0.290 > ¼).

### Item 5 — K-closedness implies the regularity clause (my derivation, written before reading the paper's argument)

Claim: if T is (k₀,m)-K-closed with constant C, u ∈ H_{k₀} and Tu ∈ ℓ_m, then u ∈ H_m.

Proof. K(τ, Tu; ℓ_{k₀}, ℓ_m) ≤ τ‖Tu‖_{ℓ_m} (decomposition Tu = 0 + Tu). For τ ∈ (0,1] pick u = u₀^τ + u₁^τ with
‖u₀^τ‖_{H_{k₀}} + τ‖u₁^τ‖_{H_m} ≤ Cτ‖Tu‖_{ℓ_m} + τ² (the τ² handles Tu = 0). Then ‖u₀^τ‖_{H_{k₀}} → 0, so u₁^τ → u in H_{k₀},
and ‖u₁^τ‖_{H_m} ≤ C‖Tu‖_{ℓ_m} + 1. A bounded sequence in the Hilbert space H_m has a weakly convergent subsequence,
u₁^{τ_j} ⇀ v in H_m; the inclusion H_m → H_{k₀} is bounded, hence weak-weak continuous, so u₁^{τ_j} ⇀ v in H_{k₀}, and v = u
because u₁^{τ_j} → u in norm there. Thus u ∈ H_m, with ‖u‖_{H_m} ≤ C‖Tu‖_{ℓ_m}. ∎

The same argument works verbatim for G in the example of §9 (Hilbert spaces H₀^{k₀} ⊃ H₀^m, ℓ²(⟨n⟩^{2k₀}) ⊃ ℓ²(⟨n⟩^{2m})).
Application: u_N ∈ H₀^{2N}, Gu_N is finitely supported, and u_N ∉ H^{2N+1}(ℝ) (the (2N)-th derivative jumps), so G is not
(k₀,m)-K-closed whenever k₀ ≤ 2N < m (integers). For (k₀,m) = (1,2), u = sin x·1_{[0,2π]} does the same (u ∈ H¹_0 ∖ H²).

### Comparison with the paper (items 3, 4, 5), after reading lines 862–889

- **Item 3 (Proposition 9.1), lines 862–866.** Same structure as mine. The paper proves u_N ∈ H₀^{2N} directly with the cutoffs
  v_k = u_N·η(kx)η(k(2π−x)): v_k ∈ C_c^∞((0,2π)) ⊂ 𝒟, u_N − v_k vanishes off I_k = [0,2/k] ∪ [2π−2/k,2π] (for x ∈ [2/k,2π−2/k]
  both cutoffs equal 1), and Leibniz with u_N^{(i)} = O(min(x,2π−x)^{2N−i}) gives (u_N − v_k)^{(j)} = O(k^{j−2N}) on I_k, so
  ‖(u_N − v_k)^{(j)}‖_{L²} = O(k^{j−2N−1/2}) → 0 for j ≤ 2N. Checked; since u_N − v_k ∈ C^{2N−1}, its distributional
  derivative of order 2N is the piecewise one. The deductions q_{2N}(Qy) = 0 ≠ Qy, q_s ≤ q_{2N}, "(DN) needs a norm in every
  fundamental system" (Lemma 2.2 plus the remark after Definition 2.1) and non-complementedness via Remark 4.7 (𝔰(ℤ) has
  (DN) by Cauchy–Schwarz) are all correct. **Verdict: VALID.**
- **Item 4 (Proposition 9.2), lines 878–882.** Upper bound identical to mine. Lower bound: the paper uses u₁′ = 0 on (−∞,0) and
  continuity of u₁′ (cleaner than my density argument), A = ‖u₁″‖₂, x_A = min(1,(4A)^{−2}); on [0,x_A], cos x ≥ cos 1 > ½ and
  |u₁′| ≤ ¼, so |u₀′| ≥ ¼, ‖u₀‖_{H¹} ≥ ¼min(1,1/(4A)); then the two cases 4A ≤ 1 (sum ≥ ¼ ≥ ¼τ^{1/2}) and 4A > 1
  (1/(16A) + τA ≥ ½τ^{1/2} by AM–GM). All steps checked. H¹_0-membership of u by the same cutoff argument (u = O(min(x,2π−x)),
  u′ bounded, so (u − v_k)′ = O(1) on I_k): correct. The sentence "In particular, G is not (1,2)-K-closed" is immediate from
  the two bounds (¼τ^{1/2} ≤ C√2τ fails as τ → 0); the proof does not spell this out, which is acceptable. **Verdict: VALID.**
- **Item 5 (regularity paragraph), line 887.** Same weak-compactness argument as mine. The reduction to Tu ≠ 0 via Theorem 3.7
  (lower bound at level k₀) and the choice of the decomposition with constant 2C (strictly larger than the K-closedness bound
  Cτ‖Tu‖) are correct; "a sequence g₁^{τ_n} converges weakly" should be read as "along a suitable sequence τ_n → 0" — the
  sentence says exactly that. Application to the example: u = sin x·1_{[0,2π]} ∈ H¹_0, Gu finitely supported, u ∉ H²_0, so the
  argument shows G is not (1,2)-K-closed; correct. **Verdict: VALID.**
- Commentary lines 868, 884–889: correct. One wording point (optional): line 885 says Theorem 6.2 "shows that their K-functional
  is computed by a cutoff in phase space"; Theorem 6.2 is only the upper bound K ≤ C_B N_τ. The reverse bound
  N_τ(u) ≤ 2^{(1+max(p,q)m)/2}K(τ,u) (from min(W₀,τ²W₁)|u₀+u₁|² ≤ 2W₀|u₀|² + 2τ²W₁|u₁|² and (1.5)) is elementary but is not
  stated in the paper. See O-list.


### Item 8 — Theorem 5.4 (my derivation, written before reading the paper's proof, lines 582–658)

Statement read: lines 561–580; Lemmas 5.2, 5.3 and their proofs (lines 521–559) read and checked first (see Part 2).

*Parameters.* Let α₀ be the larger of the two lim sups in (1.1) and fix α with max(α₀,0) < α < ½ (strict, so that the gap
bounds hold eventually). Put ε = (1−2α)/2 ∈ (0,½) and σ = ((1+2α)/(4α))^{1/3} > 1, so 2ασ³ = (1+2α)/2 = 1 − ε. Fix
F ∈ C_c^∞((−1,1)) with ∫|F|² = 1 and F_υ = F(· − υ). Choose j₀ with λ_{j₀} ≥ 1, λ_{−j₀} ≤ −1 (same for M) such that the gaps
satisfy |λ_j|^a(λ_{j+1}−λ_j) ≤ α and |μ_j|^b(μ_{j+1}−μ_j) ≤ α for |j| ≥ j₀, and let R₀ = max(|λ_{±j₀}|, |μ_{±j₀}|). For
|j| ≥ j₀ the interval J = (λ_j,λ_{j+1}) has both endpoints of the same sign and |J| ≤ α·dist(0,J)^{−a} ≤ α ≤ ½ (on the
negative side the lim sup uses the outer endpoint, which only helps). Choose K ≥ 2 with
- (K1) K ≥ R₀ + 2;
- (K2) (K/(K − 3/2))^a ≤ σ (this also gives (K/(K−1))^a ≤ σ, (1+1/K)^a ≤ σ, and the same with b ≤ a);
- (K3) ∫|F̂(η)|²(1 + |η|/K)^{2aθ} dη ≤ σ (possible by dominated convergence, since ∫|F̂|² = 1; it implies the same with 2θ).
Let h_a = (1−ε)/(2σ²K^a), h_b = (1−ε)/(2σ²K^b), F_Λ = h_aℤ ∩ [−2K−1, 2K+1], F_M = h_bℤ ∩ [−2K−1, 2K+1].

*Gap condition for Lemma 5.3 with t = σ²U(υ), Γ = Λ′.* (i) |υ| ≤ K: U(υ) = K^a; every component of ℝ∖Λ′ meeting
(υ−1,υ+1) ⊂ (−K−1,K+1) lies in a component of ℝ∖F_Λ meeting (−K−1,K+1), of length h_a (F_Λ has spacing h_a ≤ ½ on
[−2K−1+h_a, 2K+1−h_a] ⊃ [−K−2, K+2]); and h_a = (1−ε)/(2σ²U(υ)). (ii) |υ| ≥ K: such a component contains a point x with
|x| > K − 1 ≥ R₀ + 1, so it lies in some J = (λ_j,λ_{j+1}), |j| ≥ j₀, of length ≤ ½; then dist(0,J) ≥ |υ| − 3/2 and
|J| ≤ α(|υ| − 3/2)^{−a} ≤ ασ|υ|^{−a} = (1−ε)/(2σ²U(υ)) by (K2) and 2ασ³ = 1 − ε. The M side is identical with b, h_b, V.

*Λ side.* Apply Lemma 5.3 to g = fF_υ ∈ 𝓗 (vanishing off [υ−1,υ+1]) with t = σ²U(υ), and integrate in υ (Tonelli):
1. LHS: for |x−υ| < 1, max(K,|υ|) ≥ (1−1/K)max(K,|x|), so U(υ) ≥ σ^{−1}U(x) by (K2), and
   Φ(σ⁴U(υ)²) ≥ Φ(σ²U(x)²) ≥ σ²Φ(U(x)²) by monotonicity and (P2). Since ∫|F(x−υ)|²dυ = 1, LHS ≥ σ²A_Φ(f).
2. Sum: with s = σ⁴U(υ)², σ²U(υ)Φ′(s) = s^{−1/2}·sΦ′(s) ≤ θΦ(s)/(σ²U(υ)) by (P3); for |λ−υ| < 1,
   σ^{−1}U(λ) ≤ U(υ) ≤ σU(λ), so Φ(s) ≤ Φ(σ⁶U(λ)²) ≤ σ^{6θ}Φ(U(λ)²) by (P1). The sum term is ≤ C₁S_{Φ,Λ}(f) with
   **C₁ = C_εθσ^{6θ−1}**.
3. Fourier term: (fF_υ)^(ξ) = ∫f̂(ξ−η)F̂(η)e^{−2πiυη}dη, so by Plancherel in υ and ξ ↦ ξ+η it equals
   ∫∫|f̂(ξ)|²|F̂(η)|²Φ((ξ+η)²)dξdη. Homogeneous bound: |ξ+η| ≤ ⟨ξ⟩_K(1 + |η|/K), hence by (P1)
   **Φ((ξ+η)²) ≤ (1+|η|/K)^{2θ}Φ(⟨ξ⟩_K²)** for every Φ ∈ 𝔠_θ, and by (K3) the Fourier term is ≤ σB_Φ(f).
Result: σ²A_Φ(f) ≤ σB_Φ(f) + C₁S_{Φ,Λ}(f).

*M side.* Same with f̂, M′, V, t = σ²V(υ) and Ψ(t) = Φ(t^a) ∈ 𝔠_{aθ} (P4). Since V(ξ)^{2a} = ⟨ξ⟩_K² and ⟨x⟩_K^{2a} = U(x)², the
left side is ≥ σ²B_Φ(f), the sum is ≤ C₂S_{Φ,M}(f) with **C₂ = C_ε aθ σ^{6aθ−1}** (Ψ(V(μ)²) = Φ(⟨μ⟩_K²)), and the Fourier term
is ∫∫|f(x)|²|F̂(η)|²Ψ((x−η)²) ≤ σ∫|f|²Ψ(⟨x⟩_K²) = σA_Φ(f) by (K3) (using (f̂)^(x) = f(−x)).
Result: σ²B_Φ(f) ≤ σA_Φ(f) + C₂S_{Φ,M}(f).

*Conclusion.* C₁ ≤ C₂ (θ ≤ aθ, σ > 1). Adding and subtracting the finite quantity σ(A+B):
A_Φ(f) + B_Φ(f) ≤ **C_A (S_{Φ,Λ}(f) + S_{Φ,M}(f)), C_A = C₂/(σ(σ−1))**. K, F_Λ, F_M, C_A depend on (Λ,M), p, θ (and the
fixed F) only. Separation is not used. ∎

*Why the KNS absorption is not uniform.* KNS Claim 6.2 bounds Φ_T(|ξ+η|²) ≤ (1+δ)Φ_T(ξ²) + C_δ|η|^{2θ}; after integration the
additive constant C′_δ is absorbed into δΨ_T(V(ξ)²) ≥ δΦ_T(K²) "if K is big enough". This is fine for the normalized family
Φ_T (Φ_T(1) = 1 for T ≥ 1), but 𝔠_θ is a cone (P5): for λΦ with λ → 0 a Φ-independent constant cannot be absorbed with a
fixed K. Concretely, the weights Φ_τ of Lemma 7.1 have Φ_τ(1) = τ² for τ ≤ 1, so the needed K would depend on τ. The
homogeneous bound above (or bounding the tail by a multiple of Φ(1) ≤ K^{−2}Φ(K²), the constructor's route) removes this.
By contrast KNS Claim 6.1 (the comparison of Φ_T(σ²U(υ)²) with Φ_T(σ²U(x)²)) is already uniform over 𝔠_θ: its proof uses
only convexity and (P3), Φ(t) − Φ(t′) ≤ (t−t′)Φ′(t) ≤ θ(1 − t′/t)Φ(t), giving ε₁ = θ(1 − (1−K^{−1})^{2a}) for every Φ ∈ 𝔠_θ.

### Comparison with the paper (item 8), after reading lines 582–658

Line by line:
- *Step 0.* The paper proves a pointwise bound: for |x| ≥ X₀, x ∉ Λ, the component I_Λ(x) has length ≤ α|x|^{−a}. Checked:
  with α′ < α < ½, α′ > both lim sups (so α′ > 0), j₁ ≥ j₀ with (λ_{j+1}/λ_j)^a ≤ α/α′ (gaps → 0 because |λ_j|^a·gap ≤ α′ and
  |λ_j| → ∞); for j ≥ j₁, gap ≤ α′λ_j^{−a} ≤ αλ_{j+1}^{−a} ≤ αx^{−a}; for j+1 ≤ −j₀, |x| < |λ_j| and gap ≤ α′|λ_j|^{−a} ≤ α|x|^{−a};
  every x ∉ Λ with x ≥ λ_{j₁} (resp. x ≤ λ_{−j₀}) lies in a gap with j ≥ j₁ (resp. j+1 ≤ −j₀). X₀ is implicitly the maximum of
  these thresholds for Λ and M and 1; fine. ε, σ, (5.3) and κ(K) ↓ 1 (dominated convergence, F̂ ∈ 𝒮): correct.
  (K1) K − 1 ≥ X₀, (K2) (K/(K−1))^a ≤ σ, (K3) κ(K) ≤ σ — weaker than my (K2), thanks to the pointwise form of Step 0.
- *Step 1(i).* W(x) ≤ σW(y) for |x − y| ≤ 1: for |x| > K, max(K,|y|) ≥ |x| − 1 ≥ ((K−1)/K)|x|. Correct.
- *Step 1(ii).* |υ| > K: |J| ≤ α|x|^{−a} ≤ α(|υ|−1)^{−a} ≤ ασ|υ|^{−a} = (1−ε)/(2σ²U(υ)), using (|υ|/(|υ|−1))^a ≤ (K/(K−1))^a and
  (1−ε)/(2σ²) = ασ. |υ| ≤ K: h_a < 1, i = ⌊x/h_a⌋, ih_a and (i+1)h_a ∈ (−K−2,K+2) ⊂ [−2K−1,2K+1] (K ≥ 1), x ∉ Λ′ forces
  ih_a < x < (i+1)h_a. Correct. Boundedness of components: Λ′ unbounded in both directions. Correct.
- *Step 2.* (5.5) is Lemma 5.3 with t = σ²U(υ). Left side ≥ σ²A_Φ(f) (Step 1(i), monotonicity, (P2)); sample term: (P3) at
  σ⁴U(υ)², then σ^{−1}U(λ) ≤ U(υ) ≤ σU(λ) and (P1), giving C_εθσ^{−2}σ^{6θ}σ = C₁ = C_εθσ^{6θ−1}; Fourier term via Plancherel
  in υ (η ↦ f̂(ξ−η)F̂(η) ∈ L¹∩L² because f̂ is bounded) and the substitution ζ = ξ − η; (5.6) Φ((ζ+η)²) ≤ (1+|η|/r)^{2θ}Φ(r²) ≤
  (1+|η|/K)^{2θ}Φ(⟨ζ⟩_K²) with r = ⟨ζ⟩_K ≥ K. All correct and identical to my derivation. The membership g_υ = fF_υ ∈ 𝓗 is
  asserted without comment; it holds because f ∈ H¹(ℝ) and F_υ, F_υ′ are bounded (trivial, no change needed).
- *Step 3.* Application of Step 2 to f̂ ∈ 𝓗, M′, b, V and Ψ = Φ(·^a) ∈ 𝔠_{aθ}; (f̂)^ = f(−·), U even, Ψ(V²) = Φ(⟨ξ⟩_K²),
  Ψ(⟨x⟩_K²) = Φ(U²). The three ingredients listed (Step 1, (P1)–(P3) for 𝔠_{aθ}, (K3) at exponent 2aθ) are exactly what Step 2
  uses. Correct; C₂ = C_εaθσ^{6aθ−1}.
- *Step 4.* C₁ ≤ C₂; subtraction of the finite σ(A+B); C_A = C₂/(σ(σ−1)) = C_εaθσ^{6aθ−2}/(σ−1). Correct. Dependence of the
  constants: correct.

Remark 5.5: (1) is accurate (KNS Claim 6.2 is quoted correctly; KNS line 1637 absorbs C′_δ "if K is big enough"; and
Φ_τ(K²) ≤ (θ₁/θ₀)τ²K^{2θ₁} → 0 follows from (7.1)). (2) is accurate (KNS line 1596). (3) describes a genuine difference
(KNS Claim 6.1 plus convexity is replaced by Step 1(i) with t = σ²U(υ) plus (P2)), but **it is not a change that is needed for
uniformity**: as noted above, KNS Claim 6.1 holds uniformly over 𝔠_θ. The lead sentence "Three changes make the constants
uniform over the whole class 𝔠_θ" (line 650) therefore overstates slightly. See R1.

**Verdict (item 8): VALID WITH FIXES** — the theorem and its proof are VALID as written; the only fix is the wording of the
lead sentence of Remark 5.5 (R1).

### Item 11 — Theorem 6.2 and its constants (my derivation, written before reading the paper's proof, lines 695–758)

Statement read: lines 659–692 (notation, (6.1), Lemma 6.1 with proof — checked, correct). Write W̃ = W̃_τ, Ṽ = Ṽ_τ.

*Large τ.* W₁ ≥ W₀, V₁ ≥ V₀, so W̃ ≥ min(1,τ²)W₀ and Ṽ ≥ min(1,τ²)V₀. For τ ≥ τ₀ (any τ₀ ≤ 1), N_τ(u) ≥ τ₀|u|₀ and
K(τ,u) ≤ ‖u‖_{H_{k₀}} ≤ √2|u|₀ ≤ √2τ₀^{−1}N_τ(u).

*Small τ < τ₀.* Put R = τ^{−1/(pδ)}, ρ = τ^{−1/(qδ)}, so τ²R^{2pδ} = τ²ρ^{2qδ} = 1 and **R^{2pk₀} = ρ^{2qk₀}** (= τ^{−2k₀/δ}).
With τ₀ = 2^{−max(p,q)δ/2}, R, ρ ≥ √2. Fix an even χ ∈ C_c^∞([−1,1]), 0 ≤ χ ≤ 1, χ = 1 on [−½,½]; χ_R = χ(·/R); P_ρ = Fourier
multiplier χ(·/ρ), i.e. convolution with φ_ρ, ‖⟨·⟩^rφ_ρ‖₁ ≤ D := ∫⟨z⟩^{max(p,q)m}|χ̂(z)|dz for r ≤ max(p,q)m (ρ ≥ 1); same for
R χ̂(R·). Elementary facts: (b) on |x| ≤ R, τ²W₁ ≤ 2^{pδ}W̃ (⟨x⟩² ≤ 2R²); on |x| ≥ R/2, W₀ ≤ 4^{pδ}W̃; the same on the Fourier side
with ρ, q; (a) Lemma 6.1: ∫W̃|φ_ρ*u|² ≤ 2^{pm}D²∫W̃|u|², and the analogue for Ṽ with 2^{qm}.

Decomposition u₁ = χ_R·P_ρu, u₀ = u − u₁ = Q_ρu + (1−χ_R)P_ρu (Q_ρ = I − P_ρ).
1. τ²∫W₁|u₁|² ≤ 2^{pδ}∫W̃|P_ρu|² ≤ 2^{pδ+pm}D²∫W̃|u|².
2. û₁ = Rχ̂(R·) * (χ(·/ρ)û); the second factor lives on |η| ≤ ρ where τ²V₁ ≤ 2^{qδ}Ṽ; with V₁(ξ) ≤ 2^{qm}⟨ξ−η⟩^{2qm}V₁(η) and
   Young, τ²∫V₁|û₁|² ≤ 2^{qm+qδ}D²∫Ṽ|û|². So τ²|u₁|₁² ≤ 2^{max(p,q)(m+δ)}D²N_τ(u)².
3. Q_ρu, Fourier side: support |ξ| ≥ ρ/2, so ≤ 4^{qδ}∫Ṽ|û|².
4. Q_ρu, space side: on |x| ≥ R/2, ≤ 4^{pδ}·2(1+2^{pm}D²)∫W̃|u|²; on |x| < R/2, W₀ ≤ R^{2pk₀} and
   ∫|Q_ρu|² ≤ ∫_{|ξ|≥ρ/2}|û|² ≤ 4^{qδ}(ρ/2)^{−2qk₀}∫Ṽ|û|², so this piece is ≤ 4^{qm}∫Ṽ|û|² by R^{2pk₀} = ρ^{2qk₀}.
5. g = (1−χ_R)P_ρu, space side: support |x| ≥ R/2, ≤ 4^{pδ}2^{pm}D²∫W̃|u|².
6. g, Fourier side, bulk |ξ| ≤ 2ρ: ≤ ⟨2ρ⟩^{2qk₀}∫_{|x|≥R/2}|P_ρu|² ≤ 5^{qk₀}ρ^{2qk₀}(R/2)^{−2pk₀}4^{pδ}2^{pm}D²∫W̃|u|²
   = 5^{qk₀}4^{pk₀+pδ}2^{pm}D²∫W̃|u|².
7. g, Fourier side, tail |ξ| > 2ρ: there ĝ = −(χ_RP_ρu)^ = −∫Rχ̂(R(ξ−η))χ(η/ρ)û(η)dη with |ξ−η| ≥ |ξ|/2. With
   c_n = sup⟨z⟩^n|χ̂(z)|: |ĝ(ξ)| ≤ c_n2^nR^{1−n}|ξ|^{−n}(2ρ)^{1/2}‖u‖₂, and ‖u‖₂² ≤ τ^{−2}∫W̃|u|² (W̃ ≥ τ² for τ ≤ 1). Hence the tail
   is ≤ c_n²4^n·2ρ·2^{qk₀}·2(2ρ)^{2qk₀−2n+1}/(2n−2qk₀−1)·R^{2−2n}τ^{−2}∫W̃|u|², and the power of τ in R^{2−2n}ρ^{2qk₀−2n+2}τ^{−2} is
   (2n−2)/(pδ) + (2n−2−2qk₀)/(qδ) − 2 ≥ 0 as soon as **n ≥ pδ + qk₀ + 1** (then also 2n > 2qk₀ + 1). So the tail is ≤ C·N_τ(u)².
Hence |u₀|₀² ≤ C₄N_τ(u)², τ²|u₁|₁² ≤ C₅N_τ(u)² with explicit C₄, C₅ depending on p, q, k₀, m, χ, and by (6.1)
K(τ,u) ≤ √2(|u₀|₀ + τ|u₁|₁) ≤ √2(C₄^{1/2} + C₅^{1/2})N_τ(u). Altogether **C_B = √2 max(τ₀^{−1}, C₄^{1/2} + C₅^{1/2})**. ∎

The structure (threshold τ₀ = 2^{−max(p,q)δ/2}, D_χ with exponent max(p,q)m, the integer n ≥ pδ + qk₀ + 1 for the Schwartz tail,
and the final form of C_B) is what STATUS item 11 lists; the bookkeeping of C₃ is compared below.
