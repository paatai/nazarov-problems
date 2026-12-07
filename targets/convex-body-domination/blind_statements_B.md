# Blind reconstruction B — statements only (target convex-body-domination, problem N032)

Setting and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or `blind_statements_A.md`).
In particular (see `NOTE.md` §2): ambient ℝ^d, vector dimension n; for f : ℝ^d → ℝⁿ and a cube Q, the convex body ⟨⟨f⟩⟩_Q = {⟨φ f⟩_Q : ‖φ‖_∞ ≤ 1};
the Minkowski dot product of symmetric sets A·B = sup{|a·b| : a ∈ A, b ∈ B}; for a linear operator T acting coordinatewise:
- (PW_n)(C, η): for every f ∈ L^∞_c(ℝ^d; ℝⁿ) there is an η-sparse family 𝒮 with Tf(x) ∈ C Σ_{Q∈𝒮} ⟨⟨f⟩⟩_Q 1_Q(x) a.e.;
- (F^{1,1}_n)(C, η): for all f, g ∈ L^∞_c(ℝ^d; ℝⁿ) there is an η-sparse 𝒮 with |Σ_k ⟨Tf_k, g_k⟩| ≤ C Σ_{Q∈𝒮} |Q| ⟨⟨f⟩⟩_Q · ⟨⟨g⟩⟩_Q;
- γ^{pw}_n(T) = inf{C/η : (PW_n)(C, η)}, γ^{1,1}_n(T) = inf{C/η : (F^{1,1}_n)(C, η)}.
(If `NOTE.md` §2 fixes any of these definitions differently, use `NOTE.md`'s version and say so.)

A Dini Calderón–Zygmund operator T on ℝ^d: bounded on L²(ℝ^d), with kernel K satisfying |K(x,y)| ≤ c_K|x − y|^{−d} and a Dini modulus of continuity ω
in both variables (as in Hytönen, "Some remarks on convex body domination", J. Math. Anal. Appl. 529 (2024), arXiv:2301.00617, Example 5.7).

Known tools you may use without proof (with precise references): the theory of Banach/Hilbert-space-valued Calderón–Zygmund operators (weak type
(1,1) of T ⊗ I_n on L¹(ℝ^d; ℓ²_n) and of maximal truncations, Cotlar's inequality), Lerner's local mean oscillation / grand maximal truncation
technique, John's theorem, Auerbach's lemma, the ℓ-position (MM*-estimate: every symmetric convex body K ⊂ ℝⁿ has a linear image K̃ with
M(K̃)M*(K̃) ≤ C₀ log(n + 1); Figiel–Tomczak-Jaegermann, Lewis, Pisier), and the results of Nazarov–Petermichl–Treil–Volberg (P114, `data/src/P114/`),
Hytönen (arXiv:2301.00617) and Laukkarinen–Lorist (arXiv:2608.24802) — download to /tmp, never into the repository.

## Claims to reconstruct (prove or refute each, with your own proof)

**B1 (reformulation).** (a) (PW_n)(C, η) holds for f with a family 𝒮 iff for a.e. x and all θ ∈ ℝⁿ, |T(θ·f)(x)| ≤ C Σ_{Q∈𝒮, Q∋x} ⟨|θ·f|⟩_Q (one sparse
family serving all directions θ simultaneously). (b) (PW_n)(C, η) ⇒ (F^{1,1}_n)(√(π/2) n C, η).

**B2 (pointwise, Dini CZOs).** For every Dini CZO T on ℝ^d: γ^{pw}_n(T) ≤ C_T n, with C_T independent of n (Nazarov–Petermichl–Treil–Volberg's proof gives
order n²).

**B3 (forms, Dini CZOs).** For every Dini CZO T on ℝ^d: γ^{1,1}_n(T) ≤ C_T n log(n + 1), with C_T independent of n.
