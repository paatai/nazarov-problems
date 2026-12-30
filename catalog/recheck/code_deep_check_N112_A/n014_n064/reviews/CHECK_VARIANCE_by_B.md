Curated by Paata Ivanisvili

# Check of `VARIANCE.md` by reader B (30 December, 01:54 PT)

**Result: correct.** Var|X|² ≤ 5.36 n and |cum₄|² ≤ 24.48 n hold for even isotropic log-concave laws in every dimension.

- Section 2 re-derived line by line: the Stein kernel βτ, E₀ ≤ Id, the energies (d), (e), (f), the gap (g), both bounds (h), the trace forms of P₁, P₂, P₃ (every product is of the type tr g(τ)h(β), also with noncommuting τ, β), the sign condition Q₁₂ ≥ 0, the integration with (1).
- The certificate was checked with a second program written from the text only (`code_variance/verify_J_B.py`): identity of polynomials and positive definiteness, exact.
- External input is unchanged: Lemma 6.1, the H⁻¹ inequality of Barthe and Klartag, Letwin's theorem (for the fourth cumulant).

I use both constants for 65 ≤ n ≤ 75.
