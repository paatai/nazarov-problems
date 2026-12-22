Curated by Paata Ivanisvili

# Hints (level 2) for Theorems 8–11: plan only

Read this only after an attempt at level 1 with `blind_statements_A4.md`.

**Step 0. The idea.** The Fourier transform of K(x) = x|x|^{−s−1} in ℝ^d is a multiple of ξ|ξ|^{−(d−s)−1}. The Fourier transform in the two variables y−x, z−x should therefore map a decomposition of p_s into a decomposition of p_{d−s}, and it preserves positivity. The point is to do this with kernels that satisfy the pointwise bound (A2). So do not compute Fourier transforms of general kernels; find the transformation in the variables P, Q, R.

**Step 1. Test functions.** Compute the transform on the exponentials e^{−(αP+βQ+γR)}, α,β,γ > 0, and on the powers (αP+βQ+γR)^{−s}. You will see that the transformation is, up to constants, multiplication of the Laplace density by a power of σ = αβ+βγ+γα. For the passage from order s to a smaller order this is the integration over additional variables (the operation used in the proof of Theorem 3(ii)); for the passage from s to s+2k it is a constant coefficient differential operator of order 2k in P, Q, R.

**Step 2. Multipliers.** Compute the multipliers of (αP+βQ+γR)^{−s} in dimension d: expand in the variable C = P+Q−R (on PQ = 1), use the Funk–Hecke formula and a Beta integral; the result is a ₂F₁. For the orders s and d−s the two functions ₂F₁ are related by one classical transformation. The quotient of the multipliers does not depend on α, β, γ and is positive.

**Step 3. From test functions to all kernels (part (a)).** For fixed l and τ both multipliers are integrals of the kernel against a finite measure on the cylinder (after division by the bound in (A2)). A measure that annihilates all the powers (αP+βQ+γR)^{−s} is zero: expand near a fixed (α,β,γ) and use Weierstrass' theorem.

**Step 4. Part (b).** The differential operator of Step 1 maps the class 𝓛 to kernels with (A1), (A2): look at the classes of functions in the proof of (A2) (powers of the small squared distance and of the difference of the two other squared distances). Its square root inverse is a positive integral operator, because the operator of order 2 is the wave operator of signature (1,2) and its fundamental solution is explicit. Then apply (a) in the opposite direction.

**Step 5.** Theorem 9: apply (b) to the kernel of order 13 in all large dimensions and then Theorem 3(ii). Theorem 10: apply Theorem 8 to the given list; the rest is bookkeeping. Theorem 11: apply (a) to a hypothetical positive pair.
