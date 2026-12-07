# Paper audit 2 — `paper/schwartz-interpolation/`

Referee: paper auditor 2 (independent of paper auditor 1). Audited files: `main.tex` md5 9390415e68e3c63ea84512611eef34ff,
`main.pdf` md5 9ccda7cb32ce3cac9aecbebf48350344 (checked at the start of the audit). Standards: `targets/ROLES.md`.
No git write command was run; `main.tex` and `main.pdf` were not edited. Scratch files are only in `/tmp/audit2/`
(no `code_audit2/` directory was needed). `AUDIT_paper_1.md` was not read.

Status of this file: **complete** (saved incrementally during the audit). The verdict is at the end.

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
- Commentary lines 868, 884–888: correct. One wording point (optional): line 884 says Theorem 6.2 "shows that their K-functional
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

### Comparison with the paper (item 11), after reading lines 695–758

Same decomposition u₁ = χ(·/R)P_ρu. Differences in bookkeeping only: the paper takes χ = 1 on [−1,1], supp χ ⊂ [−2,2], defines
R, ρ by ⟨R⟩^{2pδ} = τ^{−2} = ⟨ρ⟩^{2qδ} (so (B1) is an exact "iff" and (B2) W₀(R) = V₀(ρ) = τ^{−2k₀/δ}), and on the space side of
u₀ uses u₀ = (1−χ_R)u + χ_R(u − P_ρu), which avoids my moderate-weight step. Checked line by line:
- τ ≥ τ₀: W̃ ≥ τ₀²W₀, Ṽ ≥ τ₀²V₀, K_| ≤ |u|₀ ≤ τ₀^{−1}N_τ(u). Correct.
- τ < τ₀ ≤ 2^{−pδ/2}: ⟨R⟩² > 2, so R > 1; likewise ρ > 1. (B1)–(B4) correct (⟨2R⟩² ≤ 4⟨R⟩², ⟨4ρ⟩² ≤ 16⟨ρ⟩², W̃ ≥ τ²).
- φ_ρ = ρχ̂(ρ·) has Fourier transform χ(·/ρ) because χ is even; ψ_R = Rχ̂(R·) = 𝓕(χ(·/R)); ‖⟨·⟩^rφ_ρ‖₁, ‖⟨·⟩^rψ_R‖₁ ≤ D_χ
  for r ≤ max(p,q)m since R, ρ ≥ 1. u₁ ∈ C_c^∞ because χ(·/ρ)û ∈ L¹ has compact support. (6.3) is Lemma 6.1 with A = 2^{pm}.
- (i) 4^{pδ}2^{pm}D_χ²; (ii) Lemma 6.1(b) for V₁ with A = 2^{qm}, then (B3): 2^{qm}4^{qδ}D_χ². Correct.
- (iii) (1−χ_R) = 0 on [−R,R] and W₀ = W̃ outside; χ_R(u−P_ρu): W₀ ≤ W₀(2R) ≤ 4^{pk₀}W₀(R) = 4^{pk₀}V₀(ρ) ≤ 4^{pk₀}Ṽ on |ξ| ≥ ρ.
  Correct.
- (iv) bulk |ξ| ≤ 4ρ: V₀(4ρ) ≤ 16^{qk₀}V₀(ρ) = 16^{qk₀}W₀(R) ≤ 16^{qk₀}W̃ on |x| ≥ R. Tail |ξ| > 4ρ: |ξ−η| ≥ |ξ|/2 for |η| ≤ 2ρ,
  |ψ_R(z)| ≤ c_nR^{1−n}|z|^{−n}, Cauchy–Schwarz over |η| ≤ 2ρ gives (4ρ)^{1/2}‖u‖₂, ∫_{|ξ|>4ρ}⟨ξ⟩^{2qk₀}|ξ|^{−2n} ≤
  2^{qk₀+1}(4ρ)^{2qk₀−2n+1} (uses 2n − 2qk₀ − 1 ≥ 1), ‖u‖₂² ≤ τ^{−2}∫W̃|u|² ≤ (2R²)^{pδ}∫W̃|u|². Multiplying out:
  c_n²4^n·4ρ·2^{qk₀+1}·4^{2qk₀−2n+1}ρ^{2qk₀−2n+1}·2^{pδ}R^{2−2n+2pδ} = C₃R^{2−2n+2pδ}ρ^{2qk₀−2n+2} with
  **C₃ = c_n²4^{n+1}2^{qk₀+1+pδ}4^{2qk₀−2n+1} — confirmed**. Exponents: 2−2n+2pδ ≤ 0 and 2qk₀−2n+2 ≤ 0 since n ≥ pδ + qk₀ + 1
  (the paper's n is more than needed: n ≥ max(pδ, qk₀) + 1 would do; harmless).
- C₄ = 4 + 2·4^{pk₀} + 2(16^{qk₀}2^{pm}D_χ² + C₃) is the sum of all coefficients in (iii)+(iv), hence dominates each;
  C₅ = (4^{pδ}2^{pm} + 4^{qδ}2^{qm})D_χ². C_B = √2max(τ₀^{−1}, C₄^{1/2} + C₅^{1/2}) by (6.1). All confirmed.

**Verdict (item 11): VALID.** All explicit constants τ₀, D_χ, n, C₃, C₄, C₅, C_B are correct as printed.

### Item 13 — Theorem 7.2, constant C₆ and the pointwise inequality (my derivation, before reading lines 781–826)

Statement read: line 777–779 (and Lemma 7.1, lines 762–775, checked: ψ is C¹ at 1, convex, s^{−θ₁}ψ non-increasing since
sψ′ − θ₁ψ = θ₁(1−θ₁/θ₀)(s^{θ₀}−1) ≤ 0, φ ≤ ψ ≤ (θ₁/θ₀)φ, t_*^{θ₀−θ₁} = τ²; correct).

Assume p ≥ 2 ≥ q (else Lemma 3.12: f ↦ f̂ and J are isometries of the couples, so both K-functionals are preserved). Then
s₀ = 1/q, θ₀ = qk₀ ≥ 1, θ₁ = qm > θ₀. Take K, F_Λ, F_M, C_A from Theorem 5.4 with θ = θ₁, and Φ_τ ∈ 𝔠_{θ₁} from Lemma 7.1.
1. K(τ,u;H_{k₀},H_m) ≤ C_B N_τ(u) (Theorem 6.2).
2. ⟨x⟩² ≤ 2max(K,|x|)² and (U²)^{θ_j} = max(K,|x|)^{2pk_j} (aq = p), so W̃ ≤ 2^{pm}min((U²)^{θ₀},τ²(U²)^{θ₁}) ≤ 2^{pm}Φ_τ(U²);
   likewise Ṽ ≤ 2^{qm}Φ_τ(⟨ξ⟩_K²). Hence N_τ(u)² ≤ 2^{pm}(A_{Φ_τ}(u) + B_{Φ_τ}(u)); both are finite since Φ_τ ≤ (θ₁/θ₀)t^{θ₀} and
   max(K,|x|) ≤ K⟨x⟩.
3. Theorem 5.4: A + B ≤ C_A(S_{Φ_τ,Λ}(u) + S_{Φ_τ,M}(u)).
4. Φ_τ(U²)/U ≤ (θ₁/θ₀)min(U^{2θ₀−1}, τ²U^{2θ₁−1}), U^{2θ_j−1} = max(K,|λ|)^{(2k_j−1)p+1} ≤ K^{(2m−1)p+1}w_{k_j}(λ)
   (max(K,|λ|) ≤ K(1+|λ|)); on M, Φ_τ(⟨μ⟩_K²)/V(μ) ≤ (θ₁/θ₀)K^{(2m−1)q+1}min(w_{k₀},τ²w_m)(μ) since 2qk − b = (2k−1)q + 1.
   With w extended to F_Λ, F_M by (3.3): S_Λ + S_M ≤ (θ₁/θ₀)K^{(2m−1)p+1}Σ_{γ∈Λ′⊔M′}min(w_{k₀},τ²w_m)(γ)|(Tu)_γ|².
5. Points of Γ: ≤ 2K(τ,Tu;ℓ_{k₀},ℓ_m)² by Lemma 2.6. Auxiliary points F = (F_Λ∖Λ) ⊔ (F_M∖M), |γ| ≤ 2K+1:
   min(w_{k₀},τ²w_m)(γ) ≤ min(1,τ²)w_m(γ) ≤ min(1,τ²)(2K+2)^{(2m−1)p+1} and |u(γ)|², |û(γ)|² ≤ 2π‖u‖²_{H_{k₀}} (Lemma 3.2(c)),
   ‖u‖²_{H_{k₀}} ≤ c_{k₀}^{−1}‖Tu‖²_{ℓ_{k₀}} (Theorem 3.7), and the **pointwise inequality min(1,τ²)w_{k₀} ≤ min(w_{k₀},τ²w_m)**
   (true because min(1,τ²)w_{k₀} ≤ w_{k₀} and min(1,τ²)w_{k₀} ≤ τ²w_{k₀} ≤ τ²w_m) gives
   min(1,τ²)‖Tu‖²_{ℓ_{k₀}} ≤ Σ_Γmin(w_{k₀},τ²w_m)|(Tu)_γ|² ≤ 2K(τ,Tu)². So the F-part is ≤ 4π#F(2K+2)^{(2m−1)p+1}c_{k₀}^{−1}K(τ,Tu)².
Altogether K(τ,u)² ≤ C₆²K(τ,Tu)² with
C₆² = 2^{pm+1}C_B²C_A(θ₁/θ₀)K^{(2m−1)p+1}(1 + 2π#F(2K+2)^{(2m−1)p+1}c_{k₀}^{−1}). ∎

### Comparison with the paper (item 13), after reading lines 781–826

Identical architecture. Checked line by line:
- Reduction to p ≥ 2 ≥ q (lines 782–786): the chain of equalities/inequalities is correct (f ↦ f̂ is an isometry of both
  spaces of the couple onto the corresponding spaces, J likewise, T^♯û = J(Tu)); s₀ is symmetric.
- θ₀ = qk₀ ≥ 1, aθ_j = pk_j. Step 1 (finiteness, via (7.1)) and Step 2 (⟨y⟩² ≤ 2max(K,|y|)², W̃ ≤ 2^{pm}Φ(U²),
  Ṽ ≤ 2^{qm}Φ(⟨ξ⟩_K²), N_τ² ≤ 2^{max(p,q)m}(A+B)): correct.
- Step 4: e_p(1/q) = p − 1, e_q(1/q) = 3 − q > 0 (q ≤ 2); a(2θ_j − 1) = e_p(k_j); 2θ_j − b = e_q(k_j); K_* bound: correct.
  Added points: U, ⟨·⟩_K ≥ 1 so min(U^{2θ₀},τ²U^{2θ₁}) ≤ min(1,τ²)U^{2θ₁} ≤ min(1,τ²)(2K+1)^{2max(p,q)m}, dividing by U ≥ 1
  only helps, and |u(γ)|², |û(γ)|² ≤ 2π‖u‖²_{H_{k₀}} (Lemma 3.2(c)); n_F = #F_Λ + #F_M bounds the number of added points.
- Step 5: the pointwise inequality min(1,τ²)w_{k₀} ≤ w̃_τ (case τ ≥ 1: both equal w_{k₀}; τ < 1: τ²w_{k₀} ≤ w_{k₀}, τ²w_m):
  **confirmed**. **C₆² = 2^{max(p,q)m}C_A(θ₁/θ₀)(K_* + 2πn_F(2K+1)^{2max(p,q)m}c_{k₀}^{−1}) — confirmed** (my bookkeeping of
  the added points differs, (2K+2)^{(2m−1)p+1} vs (2K+1)^{2max(p,q)m}; both are valid upper bounds).
- Step 6: Lemma 2.6 (lower inequality, ω₀ = w_{k₀} ≤ ω₁ = w_m, Tu ∈ ℓ_{k₀}) gives the factor √2; the K-closedness constant
  is √2C_BC₆. Correct.

**Verdict (item 13): VALID.**

---

## Part 2. Line-by-line check of the verified core and of every other proof (duty 2)

Everything outside Part 1 was read line by line. All proofs are correct; the only points worth recording are listed.

**§1 (l. 43–148).**
- The abstract and §1.1–§1.2 state exactly what is proved: Theorem 1.1 (i)–(iv) for every supercritical pair, and Theorem 1.2
  for separated pairs.
- Also stated, and correct:
  - The equivalence with complementedness for separated pairs, credited to [CR, Corollary 4.2].
  - The proof is not constructive (abstract; l. 112).
- Example l. 58: both limits equal a/2. This is the example of [KNS, §1.2]; the code also checks it.
- l. 106: if (i) and (iii) hold, then TR is a continuous projection of 𝔯(Γ) onto X. Indeed RT = id on 𝒮 by (i), so
  (TR)² = TR, TR(𝔯(Γ)) ⊂ X, and TR = id on X.
- The outline (l. 124–138) agrees with §§4–7 (truncated weights Φ(max(K,|x|)^{2(p−1)}) and Φ(max(K,|ξ|)²); the KNS
  lower bound is used at the single level k₀). Peetre (1.4) and (1.5) are correct.

**§2.**
- Nuclearity facts and the Hilbert–Schmidt criterion (l. 153): correct (choose two successive Hilbert–Schmidt inclusions;
  their composition is trace class).
- Dual norms, (2.1), and ‖y‖*_k = 0 ⟹ y = 0: correct. The (Ω) of Def. 2.1 is equivalent to the Meise–Vogt form
  (‖y‖*_l)^{1+d} ≤ C(‖y‖*_k)^d‖y‖*_m via ϑ = 1/(1+d).
- Lemma 2.2: both chains of inequalities are correct (C₁^{1−ϑ}C₃^ϑ ≤ C₁C₃ once C₁, C₃ ≥ 1, which may be assumed).
- Lemma 2.3: correct.
  - (DN) with k₀ = 1 by Cauchy–Schwarz.
  - Dual norms by testing with truncations.
  - The exponent identity −2k(1−ϑ) − 2mϑ = −2l for ϑ = (l−k)/(m−k), and the case m ≤ l.
- Lemma 2.4: the index shift matches the weights n^{2k} of 𝔰.
- §2.3: P = id − ρπ is a projection onto j(F); the "direction of the hypotheses" remark matches [CR, §6.2].
- §2.4: K(τ,a) ≤ ‖a‖_{A₀}; invariance under J, which is injective because it is isometric on the normed space A₀.
- Lemma 2.6: both inequalities are correct. Two details are not stated, and neither is needed in the text:
  - y¹ ∈ ℓ²(ω₁), because ω₁ < τ^{−2}ω₀ where y¹ ≠ 0.
  - ω₀ ≤ ω₁ is not used.

**§3.**
- Lemma 3.2: correct ((b) uses ps, qs ≥ 1 for s ≥ s₀; (c) uses ∫(1+ξ²)^{−1} = π).
- Lemma 3.3: correct.
  - ĝ_n = φ_n ∗ f̂ with φ_n = nχ̂(n·).
  - The uniform bound 2^{qs/2}∫⟨ζ⟩^{qs}|χ̂| (Peetre and Young).
  - For h continuous with support in [−r,r] and |ξ| ≥ 2r, the support forces |ζ| ≥ n|ξ|/2 ≥ |ξ|/2. This gives decay
    ⟨ξ⟩^{−qs−1}, hence a dominating function C⟨ξ⟩^{−2} in L²_w.
  - The density/ε/3 argument, and mollification with |ρ̂| ≤ 1.
- Lemma 3.4: correct.
  - The integration-by-parts/Leibniz identity, using conj(D^b f) = D^b f̄.
  - The exponents c = 2a−i ≤ 2a ≤ ps and d = 2b−i ≤ 2b ≤ qs when s ≥ 2max(a,b)/min(p,q).
  - Extension by density, and sup|g| ≤ ‖g‖₂ + ‖g′‖₂.
- §3.2: correct.
  - The correspondence between published and arXiv numbering (l. 312).
  - Def. 3.5, Lemma 3.6, Theorem 3.7 and the regularity clause; Cor. 3.8 is immediate.
  - Lemma 3.9 is [KNS, Lemma 3.1] (journal text checked).
  - On l. 333 see O2.
- (3.3) and Lemma 3.10: correct.
  - (a) The count ≤ 1 + 2rc^{−1}(1+r)^{p−1}, and Stieltjes summation by parts (boundary term 0 because α > p).
  - (b) Completeness; the orthonormal basis w_{s+1}^{−1/2}e_γ; Σ w_s/w_{s+1} = σ_Γ; Hilbert–Schmidt inclusions, hence
    ℓ_{s+2} → ℓ_s nuclear.
  - The two comparisons with 𝔯(Γ) (2k ≥ (2s−1)max(p,q)+1+2max(p,q)).
- Remark 3.11: correct (λ_{j+1}/λ_j ≤ 3/2, λ_{j+1}^p − λ_j^p ≤ (p/2)(3/2)^{p−1}, (1+λ_{j+1})^p − (1+λ_j)^p ≥ pc).
- Lemma 3.12: correct.
  - ν_j = −λ_{−j}; equality of the lim sups, using |λ_{i+1}|/|λ_i| → 1.
  - The Fourier transform is an isometry; T^♯f̂ = J(Tf); the weights match.

**§4.**
- Lemma 4.1: correct. Part (c) is the only use of the regularity clause (through Cor. 3.8), as §10.1 says.
- Prop. 4.2: correct.
  - (iii): Σ|x_γ|‖e_γ‖_{ℓ_s} ≤ σ_Γ^{1/2}‖x‖_{ℓ_{s+1}}.
  - (ii): the exponent ((2s′−1)p+1)/2 ≤ N, with N exactly as printed in Theorem 1.1(ii); see R2.
  - (iv): unconditional convergence by the Cauchy criterion; R̄ is defined on all of ℓ_{s′}; it equals the identity on 𝒮
    and extends by density of 𝒮 in H_{s′}.
- Lemma 4.3: correct.
  - (a) by density of X in X_s.
  - (b) q_s are norms because X_s ∩ E = X; they form a fundamental system; the quotient is nuclear.
  - (c) X ≅ 𝒮 ≅ 𝔰.
- Def. 4.4 and the reverse inequality (constant max(C_{k₀},C_m)^{1/2}): correct.
- Prop. 4.5: correct.
  - Tu = −(x−Tf₀) + (x−Tf₁) gives K ≤ 2α. The slack factor 4C is legitimate since α > 0.
  - h = f₀−g₀ = f₁+g₁ ∈ H_m; both bounds; Th ∈ X_m ⊂ X_k; Cauchy–Schwarz with w_k = (w_{k₀}w_m)^{1/2}.
  - m = 2k−k₀ ∈ k₀+ℕ₀, and (q_s)_{s∈k₀+ℕ₀} is a fundamental system.
  - The constant (1+4CC_{k₀}^{1/2})(1+4CC_m^{1/2}) is right.
- Cor. 4.6 (all hypotheses of Theorem 2.5 hold) and Remark 4.7: correct.

**§5 (besides item 8).**
- The KNS weights Φ_T lie in 𝔠_θ, since tΦ′ − θΦ = θ(1−θ)T^{θ−1}(t−T) ≤ 0 on [T,∞).
- Lemma 5.2: (P1)–(P5) correct. In (P4), Ψ′(0) = 0 for a > 1 because Φ(x) = O(x); convex ∘ convex non-decreasing;
  aθ ≥ 1.
- Lemma 5.3: correct.
  - Components not in 𝒥 miss the closed interval [υ−1,υ+1].
  - Γ is countable, so the components have full measure; their endpoints lie in Γ because Γ is closed.
  - (1+ε)(1−ε)² ≤ 1; each γ is an endpoint of at most two intervals.
  - The tangent-line inequality for convex C¹ Φ, with Φ′(t²) ≥ 0; all integrals are finite since g ∈ 𝓗.
  - "No finite accumulation point" is exactly what the proof uses (Γ closed and countable).

**§6 and §7 (besides items 11 and 13).**
- Lemma 6.1: (a) Peetre with 2^{r₀} ≤ 2^{r₁} and ⟨·⟩ ≥ 1, then the minimum of two inequalities; (b) Young. (6.1) follows
  from (1.5). Correct.
- Lemma 7.1: correct.
  - C¹ at s = 1, and the derivative is non-decreasing.
  - sψ′ − θ₁ψ = θ₁(1−θ₁/θ₀)(s^{θ₀}−1) ≤ 0.
  - (P5) with A = t_*^{θ₀}, B = t_*; φ ≤ ψ ≤ (θ₁/θ₀)φ; t_*^{θ₀−θ₁} = τ².

**§8: correct.**
- Theorem 1.2: Theorem 7.2 with k₀ = s₀ and every m > s₀, Cor. 4.6, Lemma 3.10(b).
- Theorem 1.1: Claim 1.7, zero extension ((ii) is trivial for the zero functions), (iii) through the continuous restriction
  map.
- Remark 8.1: g = f(·/t), ĝ(μ/t) = t f̂(μ), a_λ = a′_{tλ}(t·), b_μ = t b′_{μ/t}(t·); dilations map each H_s boundedly
  into itself.

**§9 (besides items 3–5).**
- (a): Σ_{j≤s} n^{2j} ≤ ⟨n⟩^{2s} ≤ 2^s Σ_{j≤s} n^{2j} (binomial coefficients ≤ 2^s). Correct.
- (b) and (c): correct.
- l. 888: "no criterion that involves only the isomorphism class of the range can decide complementedness" follows from
  X ≅ 𝔰 in both settings.
- l. 888, last sentence: correct. On l. 884 see O1.

**§10.**
- Questions 10.1–10.3 are posed as questions.
- l. 893: c_{k₀} does come from the Duffin–Schaeffer lemma [KNS, Lemma 6.3] and the uniqueness theorem ([KNS, §6.2],
  journal text checked).
- l. 902 is candid about [PV].
- l. 909: the [CR] formulas come from perturbing the Radchenko–Viazovska basis via [RS2].
- l. 912: the f′(0), f̂′(0) terms are confirmed by [KNS, §1.1].

## Part 3. Wording versus status (duty 3)

- **Main theorem as verified.** Theorems 1.1 and 1.2 match `STATUS.md` l. 14–20 and the verified list, with one discrepancy:
  - The paper (l. 85) has N = ½((2s′−1)max(p,q)+1). This is exactly what Prop. 4.2(ii) proves (l. 437).
  - `STATUS.md` l. 60 and l. 107 have N = ⌈((2s′−1)max(p,q)+1)/2⌉.
  - The paper's statement is the stronger one, and it is proved; `STATUS.md` should be aligned (R2).
- **Non-constructive.** Stated in the abstract and at l. 112 (no formula for a_λ, b_μ, no explicit s′). `STATUS.md` l. 21 agrees.
- **Level-2 blind recorded.** `STATUS.md` records:
  - l. 52–53: the blind reconstruction was at level 2, and the level-1 attempt was inconclusive.
  - l. 36–41: Theorem 5.4 follows the level-2 blind route.
  - l. 48: the unused level-1 route.

  The paper correctly says nothing about internal process.
- **Credits.**
  - KNS: uniqueness, the quantitative theorem and regularity clause, the s-dependent formulas, Claim 1.7, the §6.1
    argument, Lemma 3.1, and the Duffin–Schaeffer step.
  - Cassese–Ramos: the frame language, the equivalence (Cor. 4.2), the conjecture, the 𝒟([0,2π]) example with its
    non-complementedness and the Borel map, and the remark about [PST].
  - Vogt, Vogt–Wagner, Meise–Vogt: (DN), (Ω) and the splitting theorem.
  - BBRSS, Lysen and the survey [Ra] are cited for related work.
  - Remark 5.5 records the differences from KNS §6.1, subject to R1.
- **Novelty.** l. 121 reads "As far as we can tell, Theorems 1.1 and 1.2 are new: we have not found an answer to the question of
  [KNS], or a proof of Conjecture 4.5 of [CR], in the literature." This matches `STATUS.md` l. 45. Nothing I saw contradicts
  it: [CR] has a single arXiv version, and the later preprints [BBRSS], [Ly] do not address the question.
- **Open problems.** Questions 10.1–10.3 are open; l. 902 says the tame splitting route has not been examined. `STATUS.md`
  l. 22–23 agrees.

---

## Part 4. Citations (duty 4)

Sources consulted (third-party files only in `/tmp/audit2/` or the existing `data/src/P138/`, `data/pdf/`):
journal version of [KNS] (`/tmp/audit2/kns_journal.pdf`, from the journal site via the DOI), arXiv TeX of [KNS]
(`data/src/P138/main.tex`) and its text dump `data/pdf/ax_2306.14013.txt`; arXiv TeX of [CR] (`/tmp/audit2/cr/`, arXiv:2503.15733,
the only version, v1); arXiv API records of [BBRSS] and [Ly]; the DOI handle registry for every DOI in the bibliography.

**[KNS] — all correct.**
- The quotation at l. 65–67 is verbatim (arXiv TeX l. 539–540; journal p. 90, §2.2; arXiv PDF p. 8, as the paper says).
  Optional O3 below on "Right after this corollary".
- Def. 1.5 misprint (Remark 3.1): present in both versions, exactly as described; the §6.1 final display, the §6.3 weights
  (1+|x|)^{2sp} and |ξ|^{2qs}, and the §6.2 description used in §5 are as stated.
- Remark 1.4 (a^{1/p}b^{1/q} < ½), Def. 1.6, Claim 1.7 (journal p. 88), Theorem 1.8 with its regularity clause (journal
  p. 89, l. 333 of the paper quotes it verbatim), Corollaries 2.1 and 2.2 (journal p. 89; the bound C(1+|λ|)^{(s−½)p+½} in
  Cor. 2.2) are cited with the right numbers and hypotheses. The bibliography says that numbering follows the published
  version; the paper consistently uses the published numbering (separate counters for Theorem/Lemma/Claim/Definition/
  Corollary, checked in the TeX source).

**[CR] — all correct.** Statement numbering in CR uses one shared counter per section (checked in the TeX source):
- Theorem 1.2 (perturbed nodes √(n+ε_n), |ε_n| < c(1+n)^{−5/4−δ}, even Schwartz functions, absolute convergence in 𝒮) and
  Theorem 1.3 (two even sequences, max of the two limsups ≤ c, D > 7/2, c small, all f ∈ 𝒮, convergence in 𝒮): l. 117 of
  the paper states both hypotheses exactly. "Such pairs form a subset of the supercritical range" is right (with p = q = 2
  both limits in (1.1) are 0 because D > 1).
- Definition 2.3 (Λ-frame; strong Λ-frame means T(X) complemented in Λ), Proposition 4.1 (the sampling functionals form an
  𝔰-frame for 𝒮; CR state it for (p,q)-supercritical pairs but prove it with [KNS, Theorem 2], which needs separation — the
  paper invokes it only for separated pairs, l. 106, which is the safe reading), Corollary 4.2 (𝒮-convergent formula with
  absolutely convergent synthesis ⟺ complementedness): correct numbers and content.
- Conjecture 4.5 (inside Remark 4.4, after Proposition 4.1, Corollary 4.2, Proposition 4.3): the quotation at l. 108–109 is
  verbatim.
- §6.2: "seems to be out of reach with our current methods" is verbatim; the 𝒟([0,2π]) example (range ≅ 𝒟 ≅ 𝔰 with (DN)
  and (Ω), not complemented), the exact sequence 0 → 𝒟 → 𝔰 → ℂ^ℕ → 0 built from the Borel map f ↦ (f^{(n)}(0))_n, and the
  remark that it is a counterexample to Corollary 5.4 of Pilipović–Stoeva–Teofanov "(which, if true, would have solved our
  conjecture)" are all as described at l. 117 and l. 232 (CR's bibliography key for [PST] is FFS; same authors).

**Other references.**
- [BBRSS] arXiv:2512.18677 and [Ly] arXiv:2509.17600: titles and authors match the arXiv records; the one-line descriptions
  at l. 119 match the abstracts (BBRSS: precise estimates, no Riesz basis of the KNS Hilbert space; Lysen: critical, strongly
  asymmetric uniqueness pairs, some yielding frames and hence interpolation).
- All seven DOIs in the bibliography ([KNS], [Ra], [RV], [RS1], [RS2], [V77], [VW]) exist in the DOI registry.
- [MV]: independent literature cites Meise–Vogt Chapter 29 for (DN)/(Ω) and Chapter 30 for splitting of short exact
  sequences (e.g. Pacific J. Math. 261 (2013) 237), consistent with l. 165 and l. 232. I could not access the book text, so
  the theorem number 30.1 and the phrase "proved for Fréchet–Hilbert spaces" were checked only against this secondary
  evidence and the project's earlier verbatim note on the German edition (`targets/schwartz-interpolation/audit_hostile_1.md`, A4), not
  independently. The application needs only the nuclear case (all three spaces are nuclear Fréchet–Hilbert spaces), which
  is covered by every version of the theorem.
- [VW]: the attribution "who proved it under the assumption that one of the spaces is nuclear" (l. 232) is a historical
  detail I could not verify from the 1980 paper (not accessible); see optional O4. It does not affect any proof.
- [ReSi, Theorem V.13] (Hermite representation 𝒮 ≅ 𝔰): matches my recollection of the theorem (the "N-representation for
  𝒮"), not checked against the book text. The index shift (⟨f, h_{n−1}⟩)_{n∈ℕ} matches the weights n^{2k} of 𝔰.
- [BL, Chapter 3] for K-functionals: standard and correct.

## Part 5. Build, metadata, code (duty 5 and duty 2, rerun)

- **Build.** `main.tex` copied to `/tmp/audit2/build/`; three `pdflatex -interaction=nonstopmode` passes, all exit 0. The
  final log has no warnings (the only matches of "warning" are the package name `infwarerr`), no undefined references or
  citations, no overfull or underfull boxes, no rerun request; output 20 pages. No auxiliary file was created in the paper
  directory (it contains only `main.tex`, `main.pdf`, `STATUS.md`, `code/`, and the two audit files).
- **Committed PDF is current.** `pdftotext -layout` of the rebuilt PDF and of the committed `main.pdf` are identical
  (diff empty); both have 20 pages.
- **Metadata** (`pdfinfo`, both PDFs): Title "Schwartz-convergent Fourier interpolation for all supercritical pairs",
  Author exactly "Curated by Paata Ivanisvili", Creator empty, Producer empty.
- **Author line** l. 39: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`: correct.
- **Acknowledgment** l. 918–919: unnumbered subsection "Acknowledgments" containing a single line, the project's standard
  closing line (character-for-character identical to the closing line of the other papers in `paper/`, and the line allowed
  by `BRIEF.md` l. 26; not reproduced here because of the writing rule). A case-insensitive search of `main.tex` for company,
  lab and product names finds no other occurrence.
- **Code.** `code/check_elementary.py` copied to `/tmp/audit2/` and run with one thread (`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`,
  pinned to one core): 22 of 22 checks pass in 4.5 s, and the output is byte-identical to the committed
  `code/check_elementary.txt`. The checks are randomized and not vacuous; those relevant to my items ((5.3), Step 1(i)–(ii)
  of Theorem 5.4 under (K2), (B1)–(B4) and the C₃ exponent bookkeeping of Theorem 6.2, the Theorem 7.2 exponent identities
  and min(1,τ²)w_{k₀} ≤ min(w_{k₀},τ²w_m), and the elementary facts of Propositions 9.1–9.2) agree with my derivations.

---

## Verdict

**PASS WITH MINOR REVISIONS.**

**Per-item verdicts (independent derivations, Part 1).**

| Item | Statement | Verdict |
|---|---|---|
| 3 | Proposition 9.1 | VALID |
| 4 | Proposition 9.2 | VALID |
| 5 | §9: K-closedness implies the regularity clause | VALID |
| 8 | Theorem 5.4 via the level-2 route, with Remark 5.5 | VALID WITH FIXES (R1, wording only) |
| 11 | Theorem 6.2 and the constants τ₀, D_χ, n, C₃, C₄, C₅, C_B | VALID |
| 13 | Theorem 7.2: C₆ and min(1,τ²)w_{k₀} ≤ min(w_{k₀}, τ²w_m) | VALID |

**Other duties.**
- Every other proof is correct (Part 2).
- The wording matches the status, except for N in `STATUS.md` (R2).
- The citations are correct (Part 4). The [MV], [VW] and [ReSi] details were checked only against secondary sources.
- The build is clean, the committed PDF is current, and the metadata, author line and closing line are as required.
- The code reproduces 22 of 22 checks single-threaded (Part 5).

**Required changes.**
- **R1** (`main.tex` l. 650, Remark 5.5, last sentence of the first paragraph). Replace "Three changes make the constants uniform over
  the whole class $\Cl_\theta$." by "Changes (1) and (2) below make the constants uniform over the whole class $\Cl_\theta$;
  change (3) is not needed for uniformity, since \cite[Claim~6.1]{KNS} already holds uniformly over $\Cl_\theta$ (its proof
  uses only convexity and (P3))."
  - Reason: the proof of KNS Claim 6.1 (journal p. 108) uses only Φ′(t) ≤ θΦ(t)/t and the monotonicity of Φ′. So it gives
    ε₁ = θ(1 − (1−K^{−1})^{2(p−1)}) for every Φ ∈ 𝔠_θ.
- **R2** (`STATUS.md` l. 60 and l. 107, not the paper). Replace "N = ⌈((2s′−1)max(p,q)+1)/2⌉" by "N = ((2s′−1)max(p,q)+1)/2".
  - Reason: this is the exponent printed in Theorem 1.1(ii) (`main.tex` l. 85), and exactly the one proved in
    Prop. 4.2(ii) (l. 437).

**Optional changes.**
- **O1** (l. 884). Replace "shows that their $K$-functional is computed by a cutoff in phase space" by "shows that their
  $K$-functional is bounded, up to a constant, by the cutoff quantity $N_\tau(u)$; the reverse inequality
  $N_\tau(u)\le2^{(1+\max(p,q)m)/2}K(\tau,u;H_{k_0},H_m)$ is elementary".
- **O2** (l. 333). Replace "Combined with Lemma~\ref{lem:intersection} it gives \cite[Corollary~2.1]{KNS}" by "Combined with
  Lemma~\ref{lem:intersection}, and with Lemma~\ref{lem:subpair} for pairs that are not separated, it gives
  \cite[Corollary~2.1]{KNS}".
  - Reason: [KNS, Corollary 2.1] is stated for all supercritical pairs.
- **O3** (l. 64). Replace "Right after this corollary they write" by "In the discussion following this corollary they write".
  - Reason: the quoted sentence is the second paragraph after the statement of Corollary 2.2, before its proof.
- **O4** (l. 232). I could not check against [VW] the attribution "who proved it under the assumption that one of the spaces
  is nuclear". If it cannot be checked, write instead "The theorem goes back to Vogt and Wagner \cite{VW} (see also \cite{V77});
  in our application all three spaces are nuclear."

---

## Re-review (round 1)

Re-reviewed on 2026-12-07 (finished 12:55 UTC).

**Files.**
- Current `main.tex` (md5 3fd4b061f80db89b2baa4704ecdea1f5, 985 lines) and `main.pdf` (md5 0b39d05307f189723c2973d69e16b929,
  20 pp.), as stated in the request.
- `STATUS.md` (md5 ced46c0b8915a70b24e74c6f52fe4b87, as recorded in `REVISIONS.md`) and `REVISIONS.md`, both read in full.
- Referee 1's report: I read its verdict and its required and optional changes.

**Method.**
- I diffed the current `main.tex` against the version I refereed (md5 9390415e68e3c63ea84512611eef34ff).
- The diff has exactly 11 hunks: l. 64, 106, 117, 196, 232, 333, 470, 650, the new Remark 8.2 (l. 846–857), l. 896, and the
  bibliography entry [Pi] (l. 955–957).
- These are exactly the changes listed in `REVISIONS.md`; no other line of the paper changed.
- Line numbers below refer to the current `main.tex`.

### Remark 8.2 (new): VALID

Remark 8.2 (l. 846–857, label `rem:i-implies-iii`) claims that for a separated supercritical pair, clause (i) of Theorem 1.1
implies clause (iii). I checked every step.

1. **The map is well defined.** Clause (i) (l. 84) requires Σ_λ|f(λ)|ρ(a_λ) + Σ_μ|f̂(μ)|ρ(b_μ) < ∞ for every f ∈ 𝒮 and every
   continuous seminorm ρ. For fixed ρ this says exactly that L_ρ f = ((f(λ)ρ(a_λ))_λ, (f̂(μ)ρ(b_μ))_μ) lies in ℓ¹(Γ). L_ρ is
   linear.
2. **The graph is closed.** Let f_n → f in 𝒮 and L_ρ f_n → z in ℓ¹(Γ).
   - Convergence in ℓ¹ implies convergence of each coordinate.
   - f ↦ f(λ) is continuous on 𝒮, and so is f ↦ f̂(μ), because the Fourier transform is continuous on 𝒮. Hence every coordinate
     of L_ρ f_n tends to the corresponding coordinate of L_ρ f, so z = L_ρ f.
   - 𝒮 is a Fréchet space and ℓ¹(Γ) is a Banach space, so the closed graph theorem makes L_ρ continuous.
3. **Reduction to a single H_k norm.**
   - By Lemma 3.4, the norms ‖·‖_{H_s} (s ≥ s₀) define the topology of 𝒮. So the continuous seminorm f ↦ ‖L_ρ f‖_{ℓ¹} is at most
     a constant times the maximum of finitely many ‖·‖_{H_{s_i}}.
   - By Lemma 3.2(b) (‖·‖_{H_s} ≤ √2‖·‖_{H_{s′}} for s₀ ≤ s ≤ s′), that maximum is at most √2‖·‖_{H_k} with k = max s_i ≥ s₀.
   - This is the first display. The numbers k and C depend on ρ, which is harmless because ρ is fixed throughout.
4. **Test functions.** With ‖f‖²_{H_k} = ∫(1+|x|^{2pk})|f(x)|²dx + ∫(1+|ξ|^{2qk})|f̂(ξ)|²dξ (the norm of 𝓗_{k,p,q}, cf. l. 394):
   - g_λ(x) = e^{−π(x−λ)²} is in 𝒮, g_λ(λ) = 1 and |ĝ_λ(ξ)| = e^{−πξ²}. Using |y+λ|^r ≤ 2^r(|y|^r + |λ|^r),
     ‖g_λ‖²_{H_k} = ∫(1+|y+λ|^{2pk})e^{−2πy²}dy + ∫(1+|ξ|^{2qk})e^{−2πξ²}dξ ≤ C′²(1+|λ|)^{2pk}.
   - h_μ(x) = e^{2πiμx}e^{−πx²} satisfies ĥ_μ(ξ) = e^{−π(ξ−μ)²}, with the normalization f̂(ξ) = ∫f(x)e^{−2πixξ}dx. So ĥ_μ(μ) = 1,
     |h_μ(x)| = e^{−πx²}, and the same computation with the two integrals exchanged gives ‖h_μ‖_{H_k} ≤ C′(1+|μ|)^{qk}.
   - C′ depends only on p, q and k.
   - The λ-coordinate of L_ρ g_λ is ρ(a_λ), so ρ(a_λ) ≤ ‖L_ρ g_λ‖_{ℓ¹} ≤ CC′(1+|λ|)^{pk}. In the same way,
     ρ(b_μ) ≤ CC′(1+|μ|)^{qk}.
5. **Summation.** For z = (x,y) ∈ 𝔯(Γ), write (1+|λ|)^{pk} = (1+|λ|)^{−2p}(1+|λ|)^{p(k+2)}. Then
   Σ_λ|x_λ|ρ(a_λ) ≤ CC′ Σ_λ(1+|λ|)^{−2p} · sup_λ(1+|λ|)^{p(k+2)}|x_λ|, and similarly for M with q.
   - Adding the two gives the second display, with the factor σ_Γ.
   - σ_Γ < ∞ is Lemma 3.10(a), which needs separation. This is the only place where separation is used, and it is why the
     remark is restricted to separated pairs.
   - The right-hand side is finite on 𝔯(Γ) and is dominated by one of the defining seminorms of 𝔯(Γ), namely the one with
     integer exponent ⌈max(p,q)(k+2)⌉.
6. **Conclusion.**
   - Step 5 holds for every ρ, so the family (x_λa_λ, y_μb_μ) is absolutely summable in 𝒮. Since 𝒮 is complete, the series
     R(x,y) converges absolutely in 𝒮.
   - R is linear, and ρ(R(x,y)) is bounded by the right-hand side of the second display, which is a continuous seminorm of z.
     So R is continuous.
   - This is clause (iii) exactly as stated at l. 89. Only the summability part of (i) is used, not the reproducing formula.

**Consequences.**
- The new sentence at l. 106 is correct: complementedness gives (i) by Proposition 4.2, (i) gives (iii) by Remark 8.2, and (i)
  together with (iii) makes TR a continuous projection onto X, as stated at the beginning of l. 106.
- Hence the sentence of the abstract (l. 44) that claims, for separated pairs, the equivalence with (i) alone is now proved in
  the body. Referee 1's R4 is resolved by its option (b).
- The remark does not conflict with the footnote of [CR] (TeX l. 981–983). That footnote concerns expansions that converge in 𝒮
  without being absolutely convergent. Clause (i) asks for absolute convergence under every continuous seminorm, and that is
  what makes the closed-graph map ℓ¹-valued.
- In the PDF the remark is numbered Remark 8.2, and the reference at l. 106 resolves to "Remark 8.2".
- `STATUS.md` records the remark as new and awaiting both referees (table row l. 86, item 15 at l. 133–134). For my part it is
  confirmed.

### (a) Required changes of both reports

| Change | Where | Status |
|---|---|---|
| My R1 | l. 650, Remark 5.5 | Applied verbatim. The PDF shows the changes labelled (1), (2), (3) directly after the sentence. |
| My R2 | `STATUS.md` | Applied. N = ((2s′−1)max(p,q)+1)/2 at l. 63 (table) and l. 111 (item 7). No ceiling remains in the file. |
| Referee 1's R1 | l. 196, proof of Lemma 2.2 | Applied, with one added clause. Correct, see below. |
| Referee 1's R2 | l. 232, after Theorem 2.5 | Applied verbatim. Checked in the original source, see below. |
| Referee 1's R3 | l. 117 | Applied verbatim. Consistent with l. 106. |
| Referee 1's R4 | l. 106 and Remark 8.2 | Applied by option (b). VALID, see above. |

- **Referee 1's R1, the added clause.** The added clause "since every element of G′ has the form y∘A, both properties pass from
  F to G" is correct.
  - For z ∈ G′ we have z = (z∘A^{−1})∘A.
  - Since A is onto, the dual norm of y∘A with respect to ‖A·‖_k is sup{|y(Ag)| : ‖Ag‖_k ≤ 1} = ‖y‖*_k.
  - The clause completes the argument and adds no claim.
- **Referee 1's R2, checked in the original.** I read Vogt–Wagner, Studia Math. 67 (1980), p. 226, in the publisher's CC-BY
  scan (downloaded to `/tmp` and deleted after reading).
  - Satz 1.4 reads: "Sei 0 → E → G →^q F → 0 eine exakte Sequenz nuklearer (F)-Räume, E habe die Eigenschaft (Ω). Sei H
    abgeschlossener Unterraum von s und φ ∈ L(H,F). Dann existiert ein ψ ∈ L(H,G), so daß φ = q∘ψ."
  - Combined with [V77], this gives the splitting. If F is nuclear with (DN), then F is isomorphic to a closed subspace H of 𝔰.
    Take φ to be that isomorphism; then ψ∘φ^{−1} is a right inverse of q.
  - So the new text at l. 232 is accurate, and it resolves my O4.

### (b) The other changes

- **My O1, first half only (l. 896).** "Bounded, up to a constant, by the cutoff quantity N_τ(u)" is exactly the inequality of
  Theorem 6.2. It adds no claim.
- **My O2 (l. 333) and O3 (l. 64).** Applied verbatim.
- **Referee 1's O1 (the N in `STATUS.md`).** This is the same as my R2, and it is done.
- **Referee 1's O2 (l. 470 and [Pi]).** The sentence is correct.
  - X_s = T(H_s) by definition (l. 407). Theorem 3.7 gives c_s‖u‖²_{H_s} ≤ ‖Tu‖²_{ℓ_s} ≤ C_s‖u‖²_{H_s}, and Lemma 4.1(b) says
    that X_s is closed. So T maps H_s isomorphically onto X_s.
  - Because T is injective, decompositions of Tu in (X_{k₀}, X_m) correspond to decompositions of u in (H_{k₀}, H_m). So the two
    K-functionals agree up to constants.
  - By Lemma 4.1(c), X_{k₀} ∩ ℓ_m = X_m. So with S = X_{k₀} one has (S ∩ ℓ_{k₀}, S ∩ ℓ_m) = (X_{k₀}, X_m), and Definition 4.4
    becomes Pisier's K-closedness, up to constants.
  - The [Pi] data agree with Crossref: G. Pisier, Pacific J. Math. 155 (1992), no. 2, 341–368, the same title, and
    doi:10.2140/pjm.1992.155.341.
  - The entry is in correct alphabetical order, after [PST].
- **No other new claims.** The only new mathematical statements are Remark 8.2 with its pointer at l. 106, and the Pisier sentence.
  Both are verified above.

### (c) Declined items

- **Second half of my O1.** This was the reverse bound N_τ(u) ≤ 2^{(1+max(p,q)m)/2}K. The reviser declined it in order not to add a
  statement. This is sound: the change was optional, and the wording kept is accurate without it.
- **My O4.** Superseded by referee 1's R2, which settles the attribution against the original (confirmed above). This is sound.
- **Referee 1's R4, option (a).** It was not taken; option (b) was taken instead. Referee 1 allowed either option.

### (d) Build, PDF, metadata, writing rule

- **Build.** I copied `main.tex` to `/tmp/audit2/rr1/build/` and ran three `pdflatex -interaction=nonstopmode` passes, all exit 0.
  - The log of pass 3 has no LaTeX or package warning, no undefined reference or citation, no overfull or underfull box, and no
    rerun request. The only matches are the package names `infwarerr` and `rerunfilecheck`.
  - The output has 20 pages.
- **Committed PDF.** The `pdftotext -layout` output of the committed `main.pdf` is identical to that of the rebuilt PDF (0 diff
  lines), so the committed PDF is current.
- **Metadata.** `pdfinfo` gives, for both PDFs: Title "Schwartz-convergent Fourier interpolation for all supercritical pairs",
  Author "Curated by Paata Ivanisvili", empty Creator and Producer, 20 pages. Line 5 (`\hypersetup`) and line 39 (the author line)
  are unchanged.
- **Writing rule.** The only company or product names in `main.tex` are in the standard closing line (l. 931, under the unnumbered
  Acknowledgments heading at l. 930). It is unchanged and is not reproduced here.
- **Hygiene.** There are no auxiliary files in the paper directory. I removed my `/tmp` build auxiliaries afterwards.
- **This round.** I wrote only this section, did not edit `main.tex` or `main.pdf`, and ran no git write command.

### Optional note (not required)

- At l. 117, "is equivalent to" could read "is, for separated pairs, equivalent to".
  - [CR, Corollary 4.2] is formulated with 𝔰 ⊕ 𝔰, which coincides with 𝔯(Λ⊔M) for separated pairs (Remark 3.11).
  - The paragraph at l. 106 already states the equivalence this way, so the sentence is not misleading in context.

### Verdict (round 1)

**PASS.**
- Remark 8.2 is VALID: the closed-graph argument is complete and rigorous, and it needs no change.
- Every required change of both reports is applied correctly and completely. The other changes are correct and add no claim
  beyond Remark 8.2 and the Pisier sentence, both verified. The declined items are soundly reasoned.
- The build is clean, the committed PDF is current, and the metadata and writing rule comply.
- No required change remains.
