Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1), second part: indicator functions with thin spectrum (N161)

Definitions, hypotheses and conclusions only.

**Notation.** f̂(x) = ∫ f(t)e^{−itx}dt. |A| is the Lebesgue measure of A ⊂ ℝ. H¹(ℝ) is the Sobolev space with ‖f‖²_{H¹} = ‖f‖₂²+‖f′‖₂². ℤ^{(∞)} is the set of integer sequences N = (N_1, N_2, …) with finitely many nonzero terms; N·λ = ΣN_iλ_i for λ ∈ ℝ^ℕ. For S ⊂ ℝ of finite measure 1_S is the indicator function, and spec 1_S is the closed support of the continuous function (1_S)^.

**Theorem 1.** Let B_N ∈ H¹(ℝ), N ∈ ℤ^{(∞)}, with Σ_N‖B_N‖_{H¹} < ∞. Let λ^{(k)} ∈ ℝ^ℕ, k = 1, 2, …, be such that |N·λ^{(k)}| → ∞ as k → ∞ for every fixed N ≠ 0. Put F_k(t) = Σ_N B_N(t)e^{i(N·λ^{(k)})t}. If there is a finite set D ⊂ ℂ such that every F_k takes its values in D almost everywhere, then B_N = 0 for all N.

**Theorem 2.** Let S ⊂ ℝ be measurable, 0 < |S| < ∞, and Q = {x : (1_S)^(x) ≠ 0}. Let α: Q → ℝ be measurable with α(0) = 0 and

α(x)+α(y) = α(x′)+α(y′) whenever x, y, x′, y′ ∈ Q and x+y = x′+y′.

If ∫_Q |x−α(x)| |(1_S)^(x)|² dx < ∞, then α(x) = x for almost every x ∈ Q.

**Corollary 3.** Let W > 0 and let Λ ⊂ ℝ be a set such that any two distinct elements of Λ+Λ differ by more than 4W. If |S| < ∞ and spec 1_S ⊂ Λ+[−W,W], then |S| = 0.

**What to report.** For each statement: VALID / NOT RECONSTRUCTED / FALSE, with a complete proof of your own or the exact place where it fails, and any hypothesis that you found superfluous or missing.
