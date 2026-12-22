Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): operator measures that embed analytic vector functions

FIRST VERSION, saved 23:45 PT, Monday 21 December 2026. Only `blind_statements_A.md` of this target was read. No literature search yet.

## Verdicts (preliminary; proofs are being written out)

| Claim | Verdict | Route |
|---|---|---|
| Theorem 1, (a)⇔(b)⇔(c)⇔(d), comparable constants | expected VALID | (a)⇒(b): moving points + extremal problem + separation; (b)⇒(c): φ = Ψ*Ψ/(2‖Ψ‖²); (c)⇒(d): Itô; (d)⇒(a): F_t = f(B_t) |
| Theorem 2 (constant 1) | expected VALID | the same extremal problem with point masses |
| Theorem 3 | expected VALID | Q^{-1} is a normalized reproducing kernel; Schur complement = extremal problem for functions vanishing at z |
| Corollary 4 | expected VALID | reflection z → conj z |
| Corollary 5 | expected VALID (given the black box) | subharmonicity of ‖Wx‖² |
| Proposition 6 | expected VALID | Green potential of a smooth majorant of m_μ |

## Key ideas (to be expanded)
1. *Moving points.* If μ embeds H²(H) with constant C_a and a(w) is a Borel map with ρ(a(w),w) ≤ R < 1, then ∫(dμ(w)f(a(w)),f(a(w))) ≤ C(R)C_a‖f‖². Proof: on the annulus 1−|w| ~ 2^{-n} the part of (1−|w|²)^k f^{(k)}(w)/k! with frequencies ~ 2^{n+s} is a scalar function of size ≤ C^k 2^{sk}e^{-2^s/2}/k! times an analytic polynomial of norm ≤ ‖Δ_{n+s}f‖; scalar factors are harmless in L²(μ). Sum over n (orthogonality), then over s; then Taylor's formula, and iteration.
2. *Extremal problem.* For given T_i ≥ 0 maximize ΣTr(N_iT_i) over all families N_i ≥ 0 with Σ∫(N_if,f)dσ_i ≤ ‖f‖². At the maximum there is an outer F ∈ H²(M_n) with columns in the eigenspace {𝓙f = f}; then F*F = ∫P_a F(a)*dν(a)F(a) on the circle, so Θ = (h_a N^{1/2}F(a))F^{-1} is inner, and Ψ = (b_aΘ_a)_a is contractive with (1−|z|²)²Ψ'(z)*Ψ'(z) ≥ γN_i.
3. *Theorem 3.* At z = 0: ∂∂̄Q−(∂̄Q)Q^{-1}(∂Q) = R_0(R_0^{-1}−R_1^{-1})R_0, where R_0, R_1 are the minima of the new norm over f(0) = x and over f = zg, g(0) = x.
