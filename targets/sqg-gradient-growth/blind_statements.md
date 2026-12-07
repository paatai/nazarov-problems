# Blind reconstruction — statements only (target sqg-gradient-growth, problem N165)

Allowed reading: `NOTE.md` §§1–3 only (source, precise restatement, known results), the sources `data/src/P039/`, `data/pdf/P039.txt`, and
published literature with precise references (download to /tmp only). Forbidden: `NOTE.md` §4 and later, `constructor_A.md`, `code_A/`, every
audit file, and `AUDIT.md`.

Setting. Critical dissipative SQG: θ_t + u·∇θ + Λθ = 0, u = R^⊥θ = (−R_2θ, R_1θ), Λ = (−Δ)^{1/2}, on 𝕋² = (ℝ/2πℤ)² (smooth data) or ℝ² (Schwartz data).
G_𝕋(M) = sup{ sup_{t≥0} ‖∇θ(t)‖_∞/‖∇θ_0‖_∞ : θ_0 smooth on 𝕋², ‖θ_0‖_∞ ≤ M } (similarly G_ℝ). Known: G ≤ exp exp(CM) on 𝕋² (Kiselev–Nazarov–Volberg),
G_ℝ(M) ≤ C_γ exp(C_γ M^γ) for every γ > 1 (Choi 2023); G ≥ 1 trivially. Rescaling: θ(x, t) = MΘ(x, Mt) solves the critical equation iff
Θ_s + U·∇Θ + (1/M)ΛΘ = 0 (check). You may use as given: global regularity of the critical equation (KNV; Choi), the maximum principle
(Córdoba–Córdoba 2004), local well-posedness of inviscid SQG in H^r (r > 2) with the Beale–Kato–Majda-type criterion (Constantin–Majda–Tabak 1994),
and Drivas–Elgindi–Jeong (Invent. Math. 2024, arXiv:2305.09582), Thm 3.10 with α = 1/2 (read its exact statement yourself).

## Claims to reconstruct (prove or refute each, with your own proof)

**S1 (large M: vanishing-viscosity transfer).** For every Θ_0 ∈ C^∞(𝕋²) with ‖Θ_0‖_∞ ≤ 1 whose inviscid SQG solution Θ is smooth on [0, S],
liminf_{M→∞} G_𝕋(M) ≥ ‖∇Θ(S)‖_∞/‖∇Θ_0‖_∞. Consequently, with the data of Drivas–Elgindi–Jeong, G_𝕋(M) → ∞ as M → ∞ (no rate). (Decide what DEJ
Theorem 3.10 provides and whether it suffices.)

**S2 (small M: no growth).** There is m_0 > 0 (the claim: m_0 = (c_D/(8α_1√α_2))^{2/3} ≈ 0.0608 with c_D = 3(ln 2)²/14, α_1 = √(2/3), α_2 = 5 ln 2/π,
coming from a nonlinear maximum principle for ∇θ and bounds on ∇u) such that if (1/2)osc θ_0 ≤ m_0, then t ↦ ‖∇θ(t)‖_∞ is non-increasing, on 𝕋² and on ℝ²;
hence G_𝕋(M) = G_ℝ(M) = 1 for 0 < M ≤ m_0. (Prove the existence of some m_0 > 0; check the claimed value if you can.)

**S3 (explicit growth at t = 0⁺).** For θ_0 = (M/2)(f(x_1) − f(x_2)) with f(x) = sin x + ¼ cos 2x on 𝕋² (so ‖θ_0‖_∞ = M), the right derivative of
log‖∇θ(t)‖_∞ at t = 0 equals M/8 − 4/3 exactly. Hence G_𝕋(M) > 1 for M > 32/3; the same holds on ℝ² (with a cut-off of this datum).

**S4 (explicit transfer; conditional rates).** Let Θ be an inviscid smooth solution on [0, S_K] with ‖∇Θ(S_K)‖_∞ ≥ 2K‖∇Θ_0‖_∞, L_K = ∫_0^{S_K} ‖∇Θ‖_∞,
P_K = max_{[0,S_K]} ‖∇Θ‖_{L²}, H_K the Hessian size at time S_K. Then G_𝕋(M) ≥ K for all M ≥ C·S_K·P_K·e^{L_K}·H_K²/K³ (C absolute, up to the
normalisation of the data); consequently a two-sided Type-I blow-up of inviscid SQG would give G_𝕋(M) ≳ M^a for some a > 0. (Decide the exact form
of a correct statement of this type and prove it; or show where it fails.)

## Output
Write `targets/sqg-gradient-growth/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim,
with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
