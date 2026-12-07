# Blind reconstruction A — statements only (target convex-body-domination, problem N032)

Setting and notation: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md`, any audit file, `code_A/`, or `blind_statements_B.md`).
In particular (see `NOTE.md` §2): ambient ℝ^d, vector dimension n; for f : ℝ^d → ℝⁿ and a cube Q, the convex body
⟨⟨f⟩⟩_{L^r(Q)} = {⟨φ f⟩_Q : ‖φ‖_{L^{r′}(Q, dx/|Q|)} ≤ 1} (⟨⟨f⟩⟩_Q for r = 1); the Minkowski dot product of symmetric sets A·B = sup{|a·b| : a ∈ A, b ∈ B}; for a linear operator T acting coordinatewise on ℝⁿ-valued functions:
- (PW_n)(C, η): for every f ∈ L^∞_c(ℝ^d; ℝⁿ) there is an η-sparse family 𝒮 with Tf(x) ∈ C Σ_{Q∈𝒮} ⟨⟨f⟩⟩_Q 1_Q(x) a.e.;
- (F^{r,s}_n)(C, η): for all f, g ∈ L^∞_c(ℝ^d; ℝⁿ) there is an η-sparse 𝒮 with |Σ_k ⟨Tf_k, g_k⟩| ≤ C Σ_{Q∈𝒮} |Q| ⟨⟨f⟩⟩_{L^r(Q)} · ⟨⟨g⟩⟩_{L^s(Q)};
- γ^{pw}_n(T) = inf{C/η : (PW_n)(C, η) holds}, γ^{r,s}_n(T) = inf{C/η : (F^{r,s}_n)(C, η) holds}.
(If `NOTE.md` §2 fixes any of these definitions differently, use `NOTE.md`'s version and say so.)

Operators: the sibling Haar shift on ℝ (d = 1), S h_J = h_{J^s} for every dyadic interval J, where J^s is the dyadic sibling of J and
h_J = |J|^{−1/2}(1_{J₋} − 1_{J₊}); the Hilbert transform H u(x) = p.v. (1/π)∫ u(y)/(x − y) dy. Both satisfy scalar sparse bounds (pointwise and
form) with absolute constants (known; cite).

Known tools you may use without proof: standard facts on sparse families and dyadic maximal functions, John's theorem, properties of support
functions and of the Minkowski dot product as recorded in `NOTE.md`, and published results with precise references.

## Claims to reconstruct (prove or refute each, with your own proof)

**A1 (lower bound for forms).** For T ∈ {S, H}, every n ≥ 1, and r, s ∈ [1, 2] with σ = 1/r + 1/s > 1: γ^{r,s}_n(T) ≥ c_σ n with c_σ > 0 depending only
on σ; for r = s = 1, γ^{1,1}_n(S) ≥ n/8.6 and γ^{1,1}_n(H) ≥ 0.049 n. (In particular no bound γ^{1,1}_n ≲ n^{α} with α < 1 can hold for all operators
with scalar sparse bounds.)

**A2 (lower bound for pointwise domination).** For T ∈ {S, H} and every n ≥ 1: γ^{pw}_n(S) ≥ √n/8.2 and γ^{pw}_n(H) ≥ 0.051 √n.

For each claim, report separately: (i) whether the ORDER (linear in n for A1, √n for A2) is reconstructed with some absolute constant, and
(ii) whether the explicit constants are reconstructed.
