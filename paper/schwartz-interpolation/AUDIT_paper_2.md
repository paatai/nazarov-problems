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

